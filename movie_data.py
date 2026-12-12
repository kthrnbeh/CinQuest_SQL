# ============================================================
# FILE: movie_data.py
# PURPOSE: Store a preloaded catalog of 50 movies.
# Each tuple contains a title, release year, and genre.
# The seed_movies() function imports this list and inserts
# the movie information into the SQLite database.
# ============================================================

MOVIES = [

    # ---------------- FANTASY (10) ----------------

    ("Cinderella", 1950, "Fantasy"),
    ("Cinderella", 2015, "Fantasy"),
    ("The Hobbit: An Unexpected Journey", 2012, "Fantasy"),
    ("The Fellowship of the Ring", 2001, "Fantasy"),
    ("The Two Towers", 2002, "Fantasy"),
    ("The Return of the King", 2003, "Fantasy"),
    ("Harry Potter and the Sorcerer's Stone", 2001, "Fantasy"),
    ("Stardust", 2007, "Fantasy"),
    ("The Chronicles of Narnia: Prince Caspian", 2008, "Fantasy"),
    ("Beauty and the Beast", 2017, "Fantasy"),

    # ---------------- ANIMATION (10) ----------------

    ("How to Train Your Dragon", 2010, "Animation"),
    ("Spirited Away", 2001, "Animation"),
    ("The Lion King", 1994, "Animation"),
    ("Howl's Moving Castle", 2004, "Animation"),
    ("My Neighbor Totoro", 1988, "Animation"),
    ("Tangled", 2010, "Animation"),
    ("Finding Nemo", 2003, "Animation"),
    ("Inside Out", 2015, "Animation"),
    ("The Incredibles", 2004, "Animation"),
    ("Kiki's Delivery Service", 1989, "Animation"),

    # ---------------- ADVENTURE (8) ----------------

    ("The Princess Bride", 1987, "Adventure"),
    ("National Treasure", 2004, "Adventure"),
    ("The Goonies", 1985, "Adventure"),
    ("Jurassic Park", 1993, "Adventure"),
    ("The Mummy", 1999, "Adventure"),
    ("Indiana Jones and the Last Crusade", 1989, "Adventure"),
    ("Pirates of the Caribbean: The Curse of the Black Pearl", 2003, "Adventure"),
    ("Journey to the Center of the Earth", 2008, "Adventure"),

    # ---------------- ROMANCE (6) ----------------

    ("Pride and Prejudice", 2005, "Romance"),
    ("Sense and Sensibility", 1995, "Romance"),
    ("You've Got Mail", 1998, "Romance"),
    ("While You Were Sleeping", 1995, "Romance"),
    ("Ever After", 1998, "Romance"),
    ("Emma", 2020, "Romance"),

    # ---------------- DRAMA (6) ----------------

    ("Little Women", 2019, "Drama"),
    ("Hidden Figures", 2016, "Drama"),
    ("Remember the Titans", 2000, "Drama"),
    ("The Pursuit of Happyness", 2006, "Drama"),
    ("Wonder", 2017, "Drama"),
    ("The Secret Garden", 1993, "Drama"),

    # ---------------- COMEDY (5) ----------------

    ("Home Alone", 1990, "Comedy"),
    ("Mrs. Doubtfire", 1993, "Comedy"),
    ("The Parent Trap", 1998, "Comedy"),
    ("Night at the Museum", 2006, "Comedy"),
    ("School of Rock", 2003, "Comedy"),

    # ---------------- ACTION (5) ----------------

    ("Iron Man", 2008, "Action"),
    ("The Avengers", 2012, "Action"),
    ("Black Panther", 2018, "Action"),
    ("The Dark Knight", 2008, "Action"),
    ("Mission: Impossible", 1996, "Action")

] #Added this with chatgpt