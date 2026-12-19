# instant-ssh

Version 0 — experimental private MCP gateway for remote SSH administration from ChatGPT Instant, Dot and Codex.

Runs as the unprivileged Linux user `instant` and uses OpenSSH aliases from `~/.ssh/config`. Tools: `ssh_hosts`, `ssh_exec`, `ssh_check`, `ssh_read_file`, `ssh_write_file`, `ssh_list_files`. File helpers require a POSIX remote shell. Full command access is intentional.

See [INSTALL.md](INSTALL.md) and [SECURITY.md](SECURITY.md). Live SSH and Secure MCP integration are not yet verified. MIT licensed.
