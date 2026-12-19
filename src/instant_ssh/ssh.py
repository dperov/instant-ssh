"""Bounded noninteractive OpenSSH execution."""
import asyncio
import os
import signal
from .config import CONFIG, hosts

LIMIT = 128 * 1024

async def execute(host, command, timeout=30, data=None):
    if host not in hosts():
        raise ValueError("Host must be an explicitly configured alias")
    if not 1 <= timeout <= 120:
        raise ValueError("Timeout must be between 1 and 120 seconds")
    if data is not None and len(data) > LIMIT:
        raise ValueError("Input exceeds limit")
    proc = await asyncio.create_subprocess_exec(
        "ssh", "-F", str(CONFIG), "-T", "-o", "BatchMode=yes",
        "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=10",
        "-o", "ClearAllForwardings=yes", "-o", "ForwardAgent=no",
        "--", host, command,
        stdin=asyncio.subprocess.PIPE if data is not None else asyncio.subprocess.DEVNULL,
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        start_new_session=True,
    )
    async def drain(stream):
        buf = bytearray()
        truncated = False
        while chunk := await stream.read(8192):
            remaining = LIMIT - len(buf)
            buf.extend(chunk[:remaining])
            truncated |= len(chunk) > remaining
        return buf.decode("utf-8", errors="replace"), truncated
    async def feed():
        if data is not None:
            try:
                proc.stdin.write(data)
                await proc.stdin.drain()
            except (BrokenPipeError, ConnectionResetError):
                pass
            finally:
                proc.stdin.close()
    tasks = [asyncio.create_task(c) for c in
             (drain(proc.stdout), drain(proc.stderr), feed(), proc.wait())]
    try:
        out, err, _, code = await asyncio.wait_for(asyncio.gather(*tasks), timeout)
    except BaseException:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        await proc.wait()
        await asyncio.gather(*tasks, return_exceptions=True)
        raise
    return {"host": host, "exit_code": code, "stdout": out[0],
            "stderr": err[0], "truncated": out[1] or err[1]}
