# Purpose: Make and manage the CineQuest database.
import sqlite3
from pathlib import Path
# Store the database beside the project's Python files.
DATABASE_NAME = Path(__file__).resolve().parent / "movies.db"

# The SQLite database connection.
def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

# Purpose: Create the tables for the CineQuest app.
def initialize_database():
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS users(
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE
            );
            CREATE TABLE IF NOT EXISTS movies(
                movie_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                release_year INTEGER NOT NULL
                    CHECK (release_year BETWEEN 1888 AND 2100),
                genre TEXT NOT NULL,
                UNIQUE (title,release_year)
            );
                
            CREATE TABLE IF NOT EXISTS watch_history(
                entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                movie_id INTEGER NOT NULL,
                rating REAL CHECK(rating BETWEEN 1 AND 5),
                watched INTEGER NOT NULL DEFAULT 0
                    CHECK (watched IN (0,1)),
                date_watched TEXT,
                review TEXT,
                favorite INTEGER NOT NULL DEFAULT 0
                    CHECK (favorite IN (0,1)),
                UNIQUE (user_id, movie_id),
                FOREIGN KEY (user_id)
                REFERENCES users(user_id)
                    ON DELETE CASCADE,
                FOREIGN KEY (movie_id)
                    REFERENCES movies(movie_id)
                    ON DELETE CASCADE
            );
            CREATE UNIQUE INDEX IF NOT EXISTS unique_movie_title_year
            ON movies(title, release_year)
          """)
        
        # Save the database changes.
        connection.commit()
    finally:
        # Close the connection when finished.
        connection.close()
