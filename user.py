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
#purpose find the user by username
def get_user(username):
    connection =get_connection()
    try:
        cursor =connection.cursor()
        cursor.execute("""
            SELECT user_id,username
            FROM users
            WHERE username=?
                       """, (username.strip(),))
        return cursor.fetchone()

    finally:
        connection.close()
#select existing profile or create a new one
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
                print(f"unable to create a profile: {error}")
