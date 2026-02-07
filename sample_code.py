import os
import sqlite3
from flask import Flask, request

app = Flask(__name__)

API_KEY = "super-secret-key-123"

conn = sqlite3.connect('data.db', check_same_thread=False)
cursor = conn.cursor()

@app.route("/user")
def get_user():
    username = request.args.get('username')
    query = f"SELECT * FROM users WHERE username = '{username}'"
    result = cursor.execute(query).fetchone()

    if result:
        return f"User found: {result}"
    return "User not found"

@app.route("/debug")
def debug():
    code = request.args.get('code')
    return str(eval(code))

@app.route("/env")
def env():
    return str(dict(os.environ))

if __name__ == "__main__":
    app.run(debug=True)
