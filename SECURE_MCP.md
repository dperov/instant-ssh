# Secure MCP Tunnel

Documentation reviewed on 2026-12-19. This is a private connector installation, not public plugin distribution.

## 1. Provision the tunnel

Open [Platform tunnel settings](https://platform.openai.com/settings/organization/tunnels). Create a tunnel named instant-ssh and retain its tunnel ID. Associate it with the Platform organization and the intended ChatGPT workspace. Creation requires Tunnels Read + Manage; runtime and connector use require Tunnels Read + Use.

Create a restricted runtime API key in [API key settings](https://platform.openai.com/settings/organization/api-keys). Do not commit it or paste it into chat.

## 2. Install the client on the gateway

Download the Linux release matching your architecture from [official releases](https://github.com/openai/tunnel-client/releases/latest), or use the download offered by Platform. Verify the release according to its published instructions and install the binary at /usr/local/bin/tunnel-client. Keep any required companion files as instructed by the release.

Start instant-ssh first:

```sh
sudo systemctl start instant-ssh
sudo systemctl status instant-ssh
ss -ltn | grep 8765
tunnel-client --version
tunnel-client help quickstart
tunnel-client profiles samples list
```

The upstream is http://127.0.0.1:8765/mcp. No inbound public port is required. Allow outbound HTTPS to api.openai.com:443 (or mtls.api.openai.com:443 for configured control-plane mTLS).

## 3. Configure and test

Use a dedicated local account for the tunnel client; it does not need the instant user's SSH keys.

```sh
sudo useradd --system --create-home --home-dir /var/lib/instant-tunnel --shell /bin/bash instant-tunnel
sudo -u instant-tunnel -H bash
read -rsp 'Tunnel runtime API key: ' CONTROL_PLANE_API_KEY
echo
export CONTROL_PLANE_API_KEY
read -rp 'Tunnel ID: ' TUNNEL_ID
tunnel-client init --sample sample_mcp_remote_no_auth \
  --profile instant-ssh --tunnel-id "$TUNNEL_ID" \
  --mcp-server-url http://127.0.0.1:8765/mcp
tunnel-client doctor --profile instant-ssh --explain
tunnel-client run --profile instant-ssh
```

If the account already exists, skip useradd. The sample name and options above follow the current upstream onboarding guide; check installed CLI help if they change. Keep the client running while discovering tools. Inspect its local readiness/admin interface as reported by the client.

## 4. Register in ChatGPT

On ChatGPT web, open Plugins, choose +, then Add custom MCP server. Name it instant-ssh, choose Tunnel as the connection method, select the tunnel or enter its ID. Select No authentication for this loopback upstream (the tunnel itself still uses OpenAI access controls). Review the elevated-risk warning, create the private plugin and install it. Never distribute this full-command-access connector to untrusted users.

In a new Instant chat select the plugin with @. Request ssh_hosts, then ssh_check for one configured alias, then ssh_exec with a harmless command such as hostname. Record the returned alias and exit code. If the tunnel is missing, check workspace association and permissions.

## 5. Persistent operation (proposed systemd configuration)

After foreground verification, stop the foreground client. As root, create /etc/instant-tunnel.env with mode 0600 using a secure local editor, containing CONTROL_PLANE_API_KEY=<your runtime key>. Do not put the literal key in shell history or the repository.

Create /etc/systemd/system/instant-tunnel.service:

```ini
[Unit]
Description=Secure MCP Tunnel for instant-ssh
After=network-online.target instant-ssh.service
Wants=network-online.target
Requires=instant-ssh.service

[Service]
User=instant-tunnel
Environment=HOME=/var/lib/instant-tunnel
WorkingDirectory=/var/lib/instant-tunnel
EnvironmentFile=/etc/instant-tunnel.env
ExecStart=/usr/local/bin/tunnel-client run --profile instant-ssh
Restart=on-failure
RestartSec=5
NoNewPrivileges=true
UMask=0077

[Install]
WantedBy=multi-user.target
```

```sh
sudo systemctl daemon-reload
sudo systemctl enable --now instant-tunnel
sudo journalctl -u instant-tunnel -n 50
```

Verify readiness and repeat the ChatGPT test. This unit is a project-specific example, not a tested upstream installation. Keep local MCP and admin listeners private; local processes able to reach the unauthenticated MCP endpoint are trusted in v0. Revoke the tunnel or runtime key if compromised.

## References

- [OpenAI Secure MCP Tunnel guide](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)
- [Official client onboarding](https://github.com/openai/tunnel-client/blob/master/docs/onboarding.md)
- [Custom MCP server registration](https://developers.openai.com/api/docs/guides/custom-mcp-server)

Live provisioning and end-to-end testing remain outstanding.
