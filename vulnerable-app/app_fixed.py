import os
import sqlite3
from html import escape

from flask import Flask, request

app = Flask(__name__)
app.config["DEBUG"] = False

DB_PATH = os.environ.get("APP_DB_PATH", "app.db")


def get_db():
    return sqlite3.connect(DB_PATH)


@app.route("/")
def index():
    return "Lab07 app"


@app.route("/user")
def get_user():
    username = request.args.get("name", "")
    conn = get_db()
    cur = conn.cursor()
    rows = cur.execute(
        "SELECT id, name, email FROM users WHERE name = ?",
        (username,),
    ).fetchall()
    conn.close()
    return {"result": rows}


@app.route("/search")
def search():
    q = escape(request.args.get("q", ""))
    return f"<h1>Results for: {q}</h1>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080)
