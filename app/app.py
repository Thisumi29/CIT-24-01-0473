import os
import time
from typing import List, Tuple

import psycopg2
from flask import Flask, redirect, render_template_string, request, url_for

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "db")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "notesdb")
DB_USER = os.getenv("DB_USER", "notesuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "notepass")

HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Docker Notes App</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 2rem; background: #f7f9fc; color: #1f2937; }
      .card { background: white; padding: 1.5rem; border-radius: 12px; box-shadow: 0 8px 20px rgba(0,0,0,0.08); max-width: 700px; }
      form { display: flex; gap: 0.75rem; margin-bottom: 1rem; }
      input[type=text] { flex: 1; padding: 0.7rem; border: 1px solid #cbd5e1; border-radius: 8px; }
      button { background: #2563eb; color: white; border: none; padding: 0.7rem 1rem; border-radius: 8px; cursor: pointer; }
      ul { padding-left: 1.2rem; }
      li { margin-bottom: 0.6rem; }
      .muted { color: #64748b; font-size: 0.95rem; }
    </style>
  </head>
  <body>
    <div class="card">
      <h1>Docker Notes App</h1>
      <p class="muted">A small multi-container web app with a persistent database.</p>
      <form method="post" action="/">
        <input type="text" name="content" placeholder="Write a note..." required>
        <button type="submit">Save Note</button>
      </form>
      <h2>Saved Notes</h2>
      {% if notes %}
        <ul>
          {% for note in notes %}
            <li>{{ note[1] }} <span class="muted">({{ note[2] }})</span></li>
          {% endfor %}
        </ul>
      {% else %}
        <p class="muted">No notes yet. Add one above.</p>
      {% endif %}
    </div>
  </body>
</html>
"""


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=5,
    )


def init_db() -> None:
    for _ in range(30):
        try:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        content TEXT NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                    """
                )
            conn.commit()
            conn.close()
            return
        except Exception:
            time.sleep(2)
    raise RuntimeError("Database did not become ready in time")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        content = request.form.get("content", "").strip()
        if content:
            conn = get_connection()
            with conn.cursor() as cur:
                cur.execute("INSERT INTO notes (content) VALUES (%s)", (content,))
            conn.commit()
            conn.close()
        return redirect(url_for("index"))

    conn = get_connection()
    with conn.cursor() as cur:
        cur.execute("SELECT id, content, created_at FROM notes ORDER BY created_at DESC")
        notes = cur.fetchall()
    conn.close()
    return render_template_string(HTML_TEMPLATE, notes=notes)


@app.route("/health")
def health():
    return "ok", 200


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=False)
