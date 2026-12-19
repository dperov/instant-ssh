#!/bin/sh
set -eu
systemctl disable --now instant-ssh
rm -f /etc/systemd/system/instant-ssh.service
systemctl daemon-reload
echo "Application files and SSH account retained for manual review."
