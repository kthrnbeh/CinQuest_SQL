#purpose make and manage the cinquest database
import sqlite3
from pathlib import Path
#storing the database beside the projects python files, guess I will find out what that means. 
DATABASE_NAME = Path(__file__).resolve().parent/"movies.db"


def get_connection():
    connection =sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys =ON")
    return connection

#Purpose tables for the cinequest app
def initialize_database():
    connection=get_connection()
    try:
        cursor =connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user(
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE
            );
            CREATE TABLE IF NOT EXISTS movies(
                movie_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                release_year INTEGER NOT NULL
                    CHECK (release_year BETWEEN 1888 AND 2100),
                genre TEXT NOT NULL,
                UNIQUE (title,release_year);
                
            CREATE TABLE IF NOT EXISTS watch_history(
                entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                movie_id INTEGER NOT NULL,
                rating REAL CHECK(rating BETWEEN 1 AND 5),
                watched INTEGER NOT NULL DEFAULT 0
                    CHECK (watched IN (0,1))
                    UNIQUE (user_id, movie_id),
                date_watched TEXT,
                review TEXT,
                favorite INTEGER NOT NULL DEFAULT 0
                    CHECK (favorite IN (0,1))
            );
            FOREIGN KEY (user_id)
                REFERENCES users(user_id)
                ON DELETE CASCADE,
            FOREIGN KEY (movie_id)
                REFERENCES users(movie_id)
                 ON DELETE CASCADE,
                     
                       
            
          """)
        #saving the database changes 
        connection.commit()
    finally:
        #end when the info is done being given
        connection.close()
