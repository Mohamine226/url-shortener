from flask import Flask, request, redirect
import sqlite3, uuid
from flask import render_template

app = Flask(__name__)


def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS urls (id INTEGER PRIMARY KEY, long_url TEXT, short_code TEXT)")
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/shorten", methods=["POST"])
@app.route("/shorten", methods=["POST"])
def shorten():
    long_url = request.form.get("url")
    short_code = str(uuid.uuid4())[:6]

    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT INTO urls (long_url, short_code) VALUES (?, ?)", (long_url, short_code))
    conn.commit()
    conn.close()

    short_url = f"http://127.0.0.1:5000/r/{short_code}"
    return render_template("result.html", short_url=short_url)

@app.route("/r/<short_code>")
def redirect_url(short_code):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT long_url FROM urls WHERE short_code=?", (short_code,))
    result = c.fetchone()
    conn.close()

    if result:
        return redirect(result[0])
    return "URL not found", 404

if __name__ == "__main__":
    init_db()
    app.run(debug=True)