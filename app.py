from flask import Flask, request, redirect
import sqlite3
import random
import string

app = Flask(__name__)

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=5))

def get_db():
    return sqlite3.connect("urls.db")


@app.route("/shorten", methods=["POST"])
def shorten():
    url = request.json["url"]
    code = generate_code()

    conn = get_db()
    conn.execute("CREATE TABLE IF NOT EXISTS urls (code TEXT, url TEXT)")
    conn.execute("INSERT INTO urls VALUES (?,?)",(code,url))
    conn.commit()
    conn.close()

    return {"short_url": f"http://localhost:5000/{code}"}


@app.route("/<code>")
def redirect_url(code):
    conn = get_db()
    result = conn.execute("SELECT url FROM urls WHERE code=?",(code,)).fetchone()
    conn.close()

    if result:
        return redirect(result[0])
    return {"error":"URL not found"}


app.run(debug=True)