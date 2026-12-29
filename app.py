import hashlib
import os

import psycopg
from flask import Flask, render_template, request

app = Flask(__name__)

def connect():
    # Settings come from the environment, so no password lives in the code.
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("POSTGRES_DB", "love"),
        user=os.getenv("POSTGRES_USER", "love"),
        password=os.getenv("POSTGRES_PASSWORD", ""),
        connect_timeout=3,
    )


def love_score(first, second):
    # Same pair of names gives the same score, in either order.
    key = "+".join(sorted([first.lower(), second.lower()]))
    return int(hashlib.sha256(key.encode()).hexdigest(), 16) % 101


@app.route("/", methods=["GET", "POST"])
def home():
    result, history, db_error, form_error = None, [], False, None

    if request.method == "POST":
        first = request.form["first"].strip()
        second = request.form["second"].strip()
        # The browser checks this too, but the server cannot trust the browser.
        if first and second:
            result = (first, second, love_score(first, second))
        else:
            form_error = "Enter both names."

    try:
        # The "with" block commits on success and closes the connection.
        with connect() as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS results "
                "(id SERIAL PRIMARY KEY, first TEXT, second TEXT, score INT)"
            )
            if result:
                # %s placeholders keep user input out of the SQL text.
                conn.execute(
                    "INSERT INTO results (first, second, score) VALUES (%s, %s, %s)",
                    result,
                )
            history = conn.execute(
                "SELECT first, second, score FROM results ORDER BY id DESC LIMIT 10"
            ).fetchall()
    except psycopg.OperationalError:
        db_error = True

    return render_template(
        "index.html",
        result=result,
        history=history,
        db_error=db_error,
        form_error=form_error,
    )


if __name__ == "__main__":
    # 0.0.0.0 so the port can be reached from outside the container.
    app.run(host="0.0.0.0", port=5000)
