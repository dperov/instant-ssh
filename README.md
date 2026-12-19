# instant-ssh

Version 0 — experimental private MCP gateway for remote SSH administration from ChatGPT Instant, Dot and Codex.

Runs as the unprivileged Linux user `instant` and uses OpenSSH aliases from `~/.ssh/config`. Tools: `ssh_hosts`, `ssh_exec`, `ssh_check`, `ssh_read_file`, `ssh_write_file`, `ssh_list_files`. File helpers require a POSIX remote shell. Full command access is intentional.

## Documentation

- [INSTALL.md](INSTALL.md): Debian gateway and Linux/Windows remote host onboarding.
- [SECURE_MCP.md](SECURE_MCP.md): official tunnel client configuration and private ChatGPT plugin registration.
- [SECURITY.md](SECURITY.md): security model and limitations.

Live SSH and Secure MCP integration are not yet verified. MIT licensed.
