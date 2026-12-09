#purpose make and manage the cinquest database
import sqlite3
from pathlib import Path
#storing the database beside the projects python files, guess I will find out what that means. 
DATABASE_NAME = Path(__file__).resolve().parent/"movies.db"


def get_connection():
    connection =sqlite3.connect(DATABASE_NAME)
    connection.execute("PRAGMA foreign_keys =ON")
    return connection