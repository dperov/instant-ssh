# instant-ssh

Version 0 — experimental MCP gateway for remote SSH administration from ChatGPT Instant, Dot and Codex.

The gateway runs as the unprivileged Linux account `instant`, uses OpenSSH and exposes only explicitly named aliases in its SSH configuration. It is intended for private installation via OpenAI Secure MCP Tunnel, not public plugin distribution.

## Tools

| Tool | Purpose |
|---|---|
| ssh_hosts | List configured literal host aliases |
| ssh_exec | Execute a remote shell command |
| ssh_check | Check noninteractive connectivity |
| ssh_read_file | Read a remote file as UTF-8 |
| ssh_write_file | Write a UTF-8 file |
| ssh_list_files | List a remote directory |

File helpers target POSIX remote hosts; ssh_exec can also target Windows OpenSSH. Each invocation is independent. Output and execution time are bounded. Remote processes may survive a local timeout.

See [INSTALL.md](INSTALL.md) and [SECURITY.md](SECURITY.md). Full command access is intentional: only connect trusted private clients and use least-privilege remote accounts.

## Status

Experimental v0. No live SSH or Secure MCP integration is claimed until tested on the installation host.

MIT licensed.
