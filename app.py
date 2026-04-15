from flask import Flask, request, jsonify
import sqlite3
import hashlib

app = Flask(__name__)


def get_db():
    return sqlite3.connect("users.db")


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def init_db():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/add_user", methods=["POST"])
def add_user():

   
    data = request.get_json()

    
    username = data["username"]
    password = data["password"]

    
    password = hash_password(password)

    
    conn = get_db()
    cursor = conn.cursor()

    
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "User added"})



@app.route("/users", methods=["GET"])
def get_users():

    conn = get_db()
    cursor = conn.cursor()

    
    cursor.execute("SELECT id, username FROM users")
    users = cursor.fetchall()

    conn.close()

    return jsonify(users)



@app.route("/delete_user", methods=["POST"])
def delete_user():

    data = request.get_json()
    username = data["username"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "User deleted"})



@app.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    username = data["username"]
    password = hash_password(data["password"])

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"})



if __name__ == "__main__":
    app.run(debug=True)