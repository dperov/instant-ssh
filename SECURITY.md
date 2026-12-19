# Security

This gateway intentionally grants arbitrary remote command execution to its authorized MCP client. Treat access as equivalent to access to the instant account's configured SSH credentials. Never publish the endpoint directly or share the installed connector with untrusted users.

Use a dedicated unprivileged account, dedicated remote keys, strict host key verification, and trusted administrator-controlled SSH configuration. ProxyCommand and other OpenSSH directives can execute local commands. The alias list is not a sandbox or a substitute for remote permissions. Wildcard-only aliases are not accepted. Included files are scanned syntactically, not evaluated for conditional applicability.

Remote output is untrusted and may contain prompt injection. Review destructive actions and avoid passing secrets in command arguments. File writes overwrite existing content and are not atomic. Timeout kills the local SSH process group but does not guarantee remote termination. No durable audit log or per-host authorization is implemented in v0.
