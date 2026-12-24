import sqlite3

connection = sqlite3.connect("tracker.db")
connection.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY, username TEXT NOT NULL UNIQUE, password_hash TEXT NOT NULL)''')
connection.commit()
connection.close()
print("Database initialized.")