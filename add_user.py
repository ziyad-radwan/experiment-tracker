import sqlite3
from werkzeug.security import generate_password_hash

username = input("New username: ")
password = input("New password: ")
password_hash = generate_password_hash(password, method="pbkdf2:sha256")

connection = sqlite3.connect("tracker.db")
connection.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
connection.commit()
for row in connection.execute("SELECT id, username FROM users"):
    print(row)
connection.close()