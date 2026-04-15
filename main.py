import sqlite3
import hashlib


conn = sqlite3.connect('users.db')
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT
)
""")
conn.commit()



def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def add_user():
    username = input("Username: ")
    password = input("Password: ")

    password = hash_password(password)

    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )
    conn.commit()

    print("User added successfully.")



def list_users():
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    if not users:
        print("No users found.")
    else:
        for user in users:
            print(user)



def delete_user():
    username = input("Username to delete: ")

    cursor.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )
    conn.commit()

    print("User deleted successfully.")



def login():
    username = input("Username: ")
    password = input("Password: ")

    password = hash_password(password)

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    user = cursor.fetchone()

    if user:
        print("Login successful")
    else:
        print("Invalid credentials")



while True:
    print("\n1. Add User")
    print("2. List Users")
    print("3. Delete User")
    print("4. Login")
    print("5. Exit")

    secim = input("Selection: ")

    if secim == "1":
        add_user()
    elif secim == "2":
        list_users()
    elif secim == "3":
        delete_user()
    elif secim == "4":
        login()
    elif secim == "5":
        print("Exiting...")
        break
    else:
        print("Invalid selection")



conn.close()