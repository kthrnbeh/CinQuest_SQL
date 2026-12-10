#purpose: User individual profiles
import sqlite3
from database import get_connection

# New User and Unique ID
def create_user(username):
    if username is None:
        username = input("Enter a username: ")
    username = username.strip()
    if not username:
        raise ValueError("username can't be empty")
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute(
            "SELECT user_id FROM users WHERE username = ?",
            (username,),
        )
        user = cursor.fetchone()
        if user:
            return user[0]

        cursor.execute("""
            INSERT INTO users(username)
            VALUES (?)""", (username,))

        #permant save of user name
        connection.commit()
        return cursor.lastrowid #generated a user id
    finally:
        connection.close()
