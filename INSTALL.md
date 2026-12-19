# Installation

Target gateway: Debian 12 or later, systemd, Python 3.11+.

## 1. Install the gateway

```sh
git clone https://github.com/dperov/instant-ssh.git
cd instant-ssh
sudo sh scripts/install.sh
sudo -u instant -H ssh-keygen -t ed25519 -f /home/instant/.ssh/id_ed25519
```

Do not overwrite an existing key. For unattended operation use a dedicated key without a passphrase or configure a managed SSH agent. The private key stays on the gateway. Only copy id_ed25519.pub to remote hosts.

## 2. Add a Linux host

On the remote Debian/Ubuntu host, as an administrator:

```sh
sudo apt-get update
sudo apt-get install -y openssh-server
sudo systemctl enable --now ssh
sudo adduser --disabled-password --gecos "" instant
sudo install -d -m 700 -o instant -g instant /home/instant/.ssh
```

Skip account creation if it already exists. On the gateway, display the public key:

```sh
sudo cat /home/instant/.ssh/id_ed25519.pub
```

On the remote host, append that single public-key line to /home/instant/.ssh/authorized_keys using an administrator editor, preserving existing keys:

```sh
sudoedit /home/instant/.ssh/authorized_keys
sudo chown instant:instant /home/instant/.ssh/authorized_keys
sudo chmod 600 /home/instant/.ssh/authorized_keys
sudo sshd -t
```

Grant access to required project directories explicitly. Do not grant blanket passwordless sudo by default. Check the effective sshd policy permits public-key authentication for this user. Restrict TCP 22 to the gateway or trusted private network.

## 3. Add a Windows host

On Windows 10/11 or Windows Server with OpenSSH Server available, run elevated PowerShell:

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
$password = Read-Host "Strong local account password" -AsSecureString
New-LocalUser -Name instant -Password $password -Description "Instant SSH remote account"
```

Skip existing components and account creation where applicable. Keep instant a standard user, not a member of Administrators. Sign in once as instant to initialize its profile; confirm the actual profile directory.

As that Windows user, run PowerShell and paste the gateway's public key when prompted:

```powershell
$ssh = Join-Path $env:USERPROFILE '.ssh'
New-Item -ItemType Directory -Force $ssh | Out-Null
$key = Read-Host "Paste the gateway public key"
$ak = Join-Path $ssh 'authorized_keys'
Add-Content -Path $ak -Value $key -Encoding ascii
$me = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
icacls $ssh /inheritance:r /grant:r "${me}:(OI)(CI)F" "*S-1-5-18:(OI)(CI)F"
icacls $ak /inheritance:r /grant:r "${me}:F" "*S-1-5-18:F"
```

Inspect ACLs with icacls and remove any unrelated explicit grants. The key file must not be writable by other ordinary users. Standard users use their own authorized_keys; Windows OpenSSH commonly uses a separate administrators_authorized_keys file for administrators, which this guide intentionally avoids.

Check %ProgramData%\ssh\sshd_config and the OpenSSH firewall rule. Restrict inbound TCP 22 to the gateway or private network. Restart sshd after configuration changes. Grant NTFS permissions only to required project directories.

The default remote shell may be cmd.exe. Use explicit PowerShell commands through ssh_exec when needed. The v0 file helpers use POSIX commands and are not supported on native Windows shells.

Microsoft references: [OpenSSH installation](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse) and [key management](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_keymanagement).

## 4. Configure gateway aliases

Edit /home/instant/.ssh/config as instant:

```sshconfig
Host linux-lab
    HostName 192.0.2.10
    User instant
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes

Host windows-lab
    HostName 192.0.2.20
    User instant
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Replace documentation IP addresses with actual addresses or Tailscale DNS names. Use explicit literal Host aliases. ProxyJump can be configured using trusted OpenSSH configuration.

```sh
sudo chmod 600 /home/instant/.ssh/config
sudo -u instant -H ssh linux-lab
sudo -u instant -H ssh windows-lab
```

Before accepting each host key, compare its fingerprint against one obtained independently from the remote administrator. Linux: ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub. Windows: ssh-keygen -lf C:\ProgramData\ssh\ssh_host_ed25519_key.pub. Exit the interactive sessions after verification.

```sh
sudo -u instant -H ssh -o BatchMode=yes -o StrictHostKeyChecking=yes linux-lab hostname
sudo -u instant -H ssh -o BatchMode=yes -o StrictHostKeyChecking=yes windows-lab hostname
sudo systemctl start instant-ssh
sudo systemctl status instant-ssh
```

## 5. Connect Secure MCP

Follow [SECURE_MCP.md](SECURE_MCP.md) to install the official tunnel client and register the private ChatGPT plugin. The local MCP endpoint is http://127.0.0.1:8765/mcp. Do not expose it publicly.

## 6. Troubleshooting

Use journalctl -u instant-ssh and test SSH directly as instant. Check ownership, key permissions, host fingerprints, firewall rules and noninteractive authentication. The service uses read-only home protection; provision keys and known_hosts outside the service. SSH configurations requiring writable local control sockets may need a separately configured writable runtime directory.

Uninstall with sudo sh scripts/uninstall.sh. SSH keys and account data are retained. Remove remote authorized keys separately when revoking access.

These instructions have not yet been tested on live Linux or Windows targets.
