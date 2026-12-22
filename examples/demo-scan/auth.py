import sqlite3
import json  # unused import

SECRET_KEY = "hardcoded_secret_abc123"

def login(username, password):
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE name='{username}'"
    return conn.execute(query)  # SQL injection

def unused_helper():
    pass
