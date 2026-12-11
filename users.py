# Purpose: Create and manage individual user profiles.
import sqlite3
from database import get_connection

# Create a new user and return their unique ID.
def create_user(username):
    if username is None:
        username = input("Enter a username: ")
    username = username.strip()
    if not username:
        raise ValueError("Username cannot be empty.")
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

        # Permanently save the username.
        connection.commit()
        return cursor.lastrowid #generated a user id
    finally:
        connection.close()
# Find the user by username.
def get_user(username):
    connection =get_connection()
    try:
        cursor =connection.execute("""
            SELECT user_id,username
            FROM users
            WHERE username=?
                       """, (username.strip(),))
        return cursor.fetchone()

    finally:
        connection.close()
# Select an existing profile or create a new one.
def select_user():
    while True:
        username =input("Enter your username please:").strip()
        if not username:
            print("Please enter a new user name")
            continue
        user = get_user(username)
        if user is not None:
            print(f"Welcome back {user[1]}!")   
            return user[0]    
        choice =input("Create a new profile? (y/n):")
        if choice.strip().lower() =='y':
            try:
                user=create_user(username)
                print(f"Welcome, {username}!")
                return user
            except (ValueError, sqlite3.IntegrityError) as error:
                print(f"Unable to create a profile: {error}")
