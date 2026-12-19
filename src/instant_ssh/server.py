"""MCP entry point."""
import os
import shlex
from mcp.server.fastmcp import FastMCP
from .config import hosts
from .ssh import execute

mcp = FastMCP("instant-ssh", host="127.0.0.1",
              port=int(os.environ.get("INSTANT_SSH_PORT", "8765")))

@mcp.tool()
def ssh_hosts() -> list[str]:
    """List explicitly configured SSH aliases."""
    return hosts()

@mcp.tool()
async def ssh_exec(host: str, command: str, timeout: int = 30) -> dict:
    """Execute a noninteractive command on the selected remote host."""
    return await execute(host, command, timeout)

@mcp.tool()
async def ssh_check(host: str) -> dict:
    """Check connectivity to a POSIX remote host."""
    return await execute(host, "echo instant-ssh-ok")

@mcp.tool()
async def ssh_read_file(host: str, path: str) -> dict:
    """Read a UTF-8 file on a POSIX host; output may be truncated."""
    return await execute(host, "cat -- " + shlex.quote(path))

@mcp.tool()
async def ssh_write_file(host: str, path: str, content: str) -> dict:
    """Overwrite a POSIX remote file with UTF-8 text; not atomic."""
    return await execute(host, "cat > " + shlex.quote(path), data=content.encode())

@mcp.tool()
async def ssh_list_files(host: str, path: str = ".") -> dict:
    """List a POSIX remote directory."""
    return await execute(host, "ls -la -- " + shlex.quote(path))

def main():
    mcp.run(transport="streamable-http")
