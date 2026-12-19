"""Discover literal aliases from trusted OpenSSH configuration."""
import glob
import re
import shlex
from pathlib import Path

CONFIG = Path.home() / ".ssh/config"
ALIAS = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\Z")

def hosts(config=CONFIG):
    seen, aliases = set(), set()
    def visit(path):
        path = Path(path).resolve()
        if path in seen:
            return
        seen.add(path)
        for line in path.read_text().splitlines():
            parts = shlex.split(line, comments=True)
            if not parts:
                continue
            key, sep, value = parts[0].partition("=")
            args = ([value] if sep and value else []) + parts[1:]
            if args and args[0] == "=":
                args = args[1:]
            if key.lower() == "host":
                aliases.update(a for a in args if ALIAS.fullmatch(a))
            elif key.lower() == "include":
                for pattern in args:
                    p = Path(pattern).expanduser()
                    if not p.is_absolute():
                        p = Path.home() / ".ssh" / p
                    for match in sorted(glob.glob(str(p))):
                        visit(match)
    visit(config)
    return sorted(aliases)
