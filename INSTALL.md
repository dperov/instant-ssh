# Installation

Target: Debian 12 or later, systemd, Python 3.11+.

```sh
git clone https://github.com/dperov/instant-ssh.git
cd instant-ssh
sudo sh scripts/install.sh
sudo -u instant -H ssh-keygen -t ed25519
sudo -u instant -H nano /home/instant/.ssh/config
```

Use the example under config/ as a template. Install the public key on each remote account. Verify host fingerprints independently and populate known_hosts using an interactive SSH connection as instant. Test each alias with:

```sh
sudo -u instant -H ssh -o BatchMode=yes example 'echo ok'
sudo systemctl start instant-ssh
sudo systemctl status instant-ssh
```

## Secure MCP

The service listens on http://127.0.0.1:8765/mcp using Streamable HTTP. Do not expose this unauthenticated endpoint publicly.

Configure the OpenAI Secure MCP Tunnel client according to the official instructions available for your account. Register the loopback MCP URL as the upstream and run the tunnel on the same host. Import the resulting private MCP connection into ChatGPT and verify ssh_hosts, then ssh_check on a configured alias.

Exact tunnel provisioning commands and account eligibility have not been verified for this release. Do not substitute a public unauthenticated reverse proxy.

## Troubleshooting

Use journalctl -u instant-ssh and test OpenSSH directly as instant. Host keys must already be trusted. Interactive passwords and passphrases are not supported by the default service. Configure dedicated restricted keys or an appropriately managed SSH agent.

Uninstall with sudo sh scripts/uninstall.sh. SSH keys and account data are deliberately retained.
