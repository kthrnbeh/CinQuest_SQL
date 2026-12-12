# Overview

This is an SQL and Python program that has a database of movies for users to review, create lists of movies they have watched or want to watch, and update, delete, or add movies to their personal accounts instead of a main account.

This was something I desired to make for a future project that will need a database of movies and related information. My hope is that by learning more about Python and SQL, I will discover ways to apply them to the needs of my other programs.

[Software Demo Video](http://youtube.link.goes.here)

# Relational Database

SQLite is used with Python 3 to access the database and store information locally in a file named `movie.db`.

**Relational Database Fields:**

- User_id
- Username
- movie_id
- title
- release_year
- entry_id
- starrating
- watched
- date_watched
- review
- favorite
- genre

**SQL Commands:**

SELECT, UPDATE, DELETE, INSERT, JOIN.

# Development Environment

- Visual Studio Code
- Python 3
- SQLite
- Tkinter
- Git
- GitHub

**Python Libraries Used:**

- sqlite3: Communicate with the relational database.
- pathlib: Manage the database file location.
- datetime: Manage and validate viewing dates.
- tkinter: Create the graphical interface.

# Useful Websites

- [ChatGPT](https://chatgpt.com/g/g-p-6b19a7b3848c8191a64421adae716009-movie-database/c/6b0f3fc2-5434-83e8-9718-b1b3ba9143b4)
- [Python Documentation](https://docs.python.org/3/)
- [Python SQLite Documentation](https://docs.python.org/3/)
- [SQLite Documentation](https://docs.python.org/3/)
- [Tkinter Documentation](https://docs.python.org/3/)
- [W3Schools SQL Tutorial](https://docs.python.org/3/)

# Future Work

- Track which streaming service each movie is available on.
- Allow multiple genres and add actors, directors, and other information.
- I would like the program to look better and be more interactive. I just don't have the time yet.