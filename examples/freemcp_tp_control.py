"""
True-positive control: genuine SQLi and hardcoded password.
These SHOULD fire and NOT be suppressed.
"""
import sqlite3

def get_user(conn, user_input: str):
    # Genuine SQLi: sqlite3, no params, user input directly
    query = f"SELECT * FROM users WHERE name = '{user_input}'"
    cursor = conn.cursor()
    cursor.execute(query)
    return cursor.fetchall()

# Genuine hardcoded password (assignment, not comparison)
DB_PASSWORD = "super_secret_12345"
