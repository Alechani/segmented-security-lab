FROM alpine:3.20

LABEL maintainer="audit-sec213"

# Only what the player needs: SSH server + curl (+ python3 for scripting).
# Optional: add "sqlmap" to the list below if you want to automate the exploit.
RUN apk add --no-cache openssh curl python3 \
 && adduser -D -s /bin/sh c213_operator \
 && printf '%s\n' \
      'PasswordAuthentication yes' \
      'PermitRootLogin no' \
      'AllowUsers c213_operator' \
    >> /etc/ssh/sshd_config

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 22
ENTRYPOINT ["/entrypoint.sh"]
