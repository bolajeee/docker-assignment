import hashlib
import os

import psycopg
from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Love Calculator</title>
<h1>Love Calculator</h1>
<form method="post">
  <label>First name <input name="first" required maxlength="50"></label>
  <label>Second name <input name="second" required maxlength="50"></label>
  <button>Calculate</button>
</form>
{% if result %}<p><strong>{{ result }}</strong></p>{% endif %}
<h2>Recent results</h2>
{% if db_error %}<p>Database not reachable, so results are not being saved.</p>{% endif %}
<ul>{% for first, second, score in history %}<li>{{ first }} + {{ second }}: {{ score }}%</li>{% endfor %}</ul>
"""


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
    result, history, db_error, new_row = None, [], False, None

    if request.method == "POST":
        first = request.form["first"].strip()
        second = request.form["second"].strip()
        score = love_score(first, second)
        result = f"{first} + {second}: {score}%"
        new_row = (first, second, score)

    try:
        # The "with" block commits on success and closes the connection.
        with connect() as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS results "
                "(id SERIAL PRIMARY KEY, first TEXT, second TEXT, score INT)"
            )
            if new_row:
                # %s placeholders keep user input out of the SQL text.
                conn.execute(
                    "INSERT INTO results (first, second, score) VALUES (%s, %s, %s)",
                    new_row,
                )
            history = conn.execute(
                "SELECT first, second, score FROM results ORDER BY id DESC LIMIT 10"
            ).fetchall()
    except psycopg.OperationalError:
        db_error = True

    return render_template_string(
        PAGE, result=result, history=history, db_error=db_error
    )


if __name__ == "__main__":
    # 0.0.0.0 so the port can be reached from outside the container.
    app.run(host="0.0.0.0", port=5000)
