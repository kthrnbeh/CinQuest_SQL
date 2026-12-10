#Purpose: movie recod and personal watchlist
import sqlite3
from database import get_connection

#movie collection
def add_movie(title,release_year,genre):
    title=title.strip()
    genre=genre.strip()
    if not title or not genre:
        raise ValueError("Title and genre required.")
    if type (release_year) is not int:
        raise ValueError("Release year must be a whole number")
    if not 1888 <= release_year <= 2100:
        raise ValueError("Release year is out of range.")

    connection = get_connection()

    try:
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO movies(
                title,release_year, genre)
                VALUES(?,?,?)""", (title, release_year, genre))
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()
def add_movie_prompt():
    title = input("TITLE:").strip()
    genre=input("GENRE:").strip()
    try:
        release_year = int(input("RELEASE YEAR:"))
        movie_id = add_movie(title,release_year,genre)
        print(f"{title} added")
        print(f"Movie ID:{movie_id}")
        return movie_id
    except ValueError as error:
        print(f"invalid movie info{error}")
    except sqlite3.IntegrityError as error:

        return None
