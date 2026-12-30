# Segmented Security Lab: SQL Injection through a Reverse Proxy

Code213 DevSecOps CAPSTONE-01. Authors: Authors: Amine Lechani (Roles 1 and 4), Amine Terroub (Role 3), Melissa Slimani (Role 2).

A self-contained vulnerable lab. The player logs into a minimal **attacker** container over SSH, proves the database is isolated, then exploits a SQL injection through the **proxy** to capture `CODE213{...}`.

> **Ethics:** everything runs on local Docker networks only. Nothing is bound to `0.0.0.0`. All accounts and flags are synthetic. Never deploy this lab on a public server.

## Architecture

```
 HOST (your laptop)
   |  ssh -p 2222 c213_operator@127.0.0.1      <- the ONLY published port (127.0.0.1:2222 -> 22)
   v
 +---------------- attack-net (10.213.77.0/24) ----------------+
 |  [attacker]  -------->  [proxy]  (nginx, 0 host ports)      |
 +--------------------------|----------------------------------+
                            | proxy is on BOTH networks
 +--------------------------v--- internal-net (internal: true) -+
 |                       [web-app] (Flask, vulnerable)          |
 |                            |                                 |
 |                         [db] (Postgres + volume + FLAG)      |
 +--------------------------------------------------------------+
```

| Service  | Networks                  | Host ports            |
|----------|---------------------------|-----------------------|
| attacker | attack-net                | 127.0.0.1:2222 -> 22  |
| proxy    | attack-net + internal-net | none                  |
| web-app  | internal-net              | none                  |
| db       | internal-net              | none                  |

`db` uses a named volume (`db-data`) and a healthcheck; `web-app` waits for `db` to be healthy, and `proxy` waits for `web-app` to be healthy.

## Launch

```bash
cp .env.example .env && docker compose up -d --build
docker compose ps
```

## SSH login

```bash
ssh -p 2222 c213_operator@127.0.0.1
# password: the value of PLAYER_PASSWORD in your .env
```

Then follow `WALKTHROUGH.md`.

## Attacker image size proof

```
final-lab-attacker:latest   f87b207fc207   87MB         23.3MB
```

(Alpine-based, must be under 300 MB.)

## How to Fix / Remediation

The bug is in `web-app/app.py`: user input is concatenated into the SQL string.

1. **Use parameterized queries** (the main fix):
   ```python
   cur.execute("SELECT id, name, description FROM products WHERE name ILIKE %s", ("%" + q + "%",))
   ```
2. **Least privilege:** the app's DB account should only read `products`, with no access to `secrets`.
3. **Don't leak errors:** return a generic error page and log details server-side.
4. **Defense in depth:** put a WAF/validation on the proxy, validate input length and characters, and keep secrets out of the same database as public data.

## Repository layout

```
compose.yaml  lab_manifest_v2.yml  .env.example  .gitignore
attacker/  proxy/  web-app/  db/  scripts/  .githooks/
README.md  WALKTHROUGH.md
```

## Cleanup

```bash
docker compose down -v
```
