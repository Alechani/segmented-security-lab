"""
INTENTIONALLY VULNERABLE demo app for the Code213 lab.
The /search endpoint builds its SQL by string concatenation -> SQL injection.
Never deploy this anywhere except the local lab.
"""
import os
import html
import psycopg2
from flask import Flask, request

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        connect_timeout=5,
    )


@app.route("/")
def index():
    return """
    <h1>Code213 Shop</h1>
    <form action="/search" method="get">
      <input name="q" placeholder="Search products">
      <button type="submit">Search</button>
    </form>
    """


@app.route("/health")
def health():
    try:
        conn = get_conn()
        conn.close()
        return "ok", 200
    except Exception:
        return "db unavailable", 503


@app.route("/search")
def search():
    q = request.args.get("q", "")
    # VULNERABILITY: user input concatenated directly into the SQL string.
    query = (
        "SELECT id, name, description FROM products "
        "WHERE name ILIKE '%" + q + "%'"
    )
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute(query)
        rows = cur.fetchall()
        conn.close()
    except Exception as exc:
        # Verbose errors help the player (and tools like sqlmap).
        return "<pre>SQL error: " + html.escape(str(exc)) + "</pre>", 500

    out = "<h2>Results</h2><ul>"
    for r in rows:
        out += "<li>#%s - %s: %s</li>" % (r[0], r[1], r[2])
    out += "</ul>"
    return out
