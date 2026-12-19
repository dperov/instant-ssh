#!/bin/sh
set -eu
[ "$(id -u)" = 0 ] || { echo "Run as root"; exit 1; }
cd "$(dirname "$0")/.."
apt-get update
apt-get install -y python3 python3-venv openssh-client
id instant >/dev/null 2>&1 || useradd --create-home --shell /bin/bash instant
install -d -m 700 -o instant -g instant /home/instant/.ssh
install -d /opt/instant-ssh
cp -r src pyproject.toml /opt/instant-ssh/
python3 -m venv /opt/instant-ssh/.venv
/opt/instant-ssh/.venv/bin/pip install /opt/instant-ssh
install -m 644 deploy/instant-ssh.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable instant-ssh
echo "Configure SSH and known_hosts before starting the service."
