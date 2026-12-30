#!/bin/sh
set -e
: "${PLAYER_PASSWORD:?PLAYER_PASSWORD must be set (see .env)}"

# Password comes from .env at runtime: nothing secret is baked into the image.
echo "c213_operator:${PLAYER_PASSWORD}" | chpasswd
ssh-keygen -A

# Foreground SSH daemon = the container's main process.
exec /usr/sbin/sshd -D -e
