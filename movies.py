# Purpose: Movie records and personal watchlist.
import sqlite3
from datetime import date
from database import get_connection
from datetime import date

#movie collection
def add_movie(title,release_year,genre,content_rating="Unknown"):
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
                title,release_year, genre,content_rating)
                VALUES(?,?,?)""", (title, release_year, genre,content_rating))
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()
        
        
# Make the movie data work so we have some movies already.
def seed_movies():
    from movie_data import MOVIES
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("PRAGMA user_version")
        version=cursor.fetchone()[0]

        if version == 0:
            cursor.executemany("""
                INSERT INTO movies (title, release_year, genre)
                VALUES (?, ?, ?)
                ON CONFLICT(title,release_year) DO NOTHING
            """, MOVIES)
            cursor.execute("PRAGMA user_version = 1")
            connection.commit()
    finally:
        connection.close()
# Let a user add a movie to the list.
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
# Connect to the user's watchlist.
def add_to_watchlist(user_id,movie_id):
    connection=get_connection()
    try:
        cursor= connection.cursor()
        cursor.execute("""
            SELECT entry_id
            FROM watch_history
            WHERE user_id =? AND movie_id=?
            """,(user_id,movie_id))
        existing_entry =cursor.fetchone()
        if existing_entry is not None:
            return False
        
        cursor.execute("""
            INSERT INTO watch_history(user_id,movie_id)
            Values(?,?)""",(user_id,movie_id))
        
        connection.commit()
        return True
    finally:
        connection.close()
# Ask which movie the current user wants to track.
def add_movie_watchlist_prompt(user_id):
    try:
        movie_id = int(input(" Enter movie_id:"))
        added=add_to_watchlist(user_id,movie_id)
        if added:
            print("added to your watchlist")
        else:
            print("You already track this movie.")
    except ValueError:
        print("Please enter valid movie_id")
    except sqlite3.IntegrityError:
        print("The movie or user doesn't exist.")
# Get every movie in the shared catalog.
def get_movies():
    connection =get_connection()
    try:
        cursor=connection.cursor()
        cursor.execute("""
            SELECT movie_id,title,release_year,genre,content_rating
            FROM movies
            ORDER BY title ASC""")
        return cursor.fetchall()
    finally:
        connection.close()
#get movie based off using an id
def get_movie(movie_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT movie_id,title,release_year,genre,content_rating
            FROM movies
            WHERE movie_id =?""",(movie_id,))
        return cursor.fetchone()
    finally:
        connection.close()
# get the user personal movie collection
def get_user_movies(user_id):
    connection =get_connection()
    try:
        cursor =connection.cursor()
        cursor.execute("""
            SELECT m.movie_id, m.title, m.release_year, m.genre, m.content_rating, wh.entry_id, wh.rating,wh.watched,wh.date_watched, wh.review,wh.favorite
            FROM movies AS m
            JOIN watch_history AS wh
                ON m.movie_id = wh.movie_id
                WHERE wh.user_id=?
                ORDER BY m.title ASC """, (user_id,))
        return cursor.fetchall()
    finally:
        connection.close()
# correct existing movie info
def update_movie(movie_id,title,release_year,genre,content_rating=None):
    title =title.strip()
    genre=genre.strip()
    if not title or not genre:
        raise ValueError("Title and genre are required.")
    if type(release_year) is not int:
        raise ValueError("Release year must be a whole number.")
    if not 1888 <= release_year <= 2100:
        raise ValueError("Release year is out of range.")
    connection=get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE movies
            SET title = ?,
                release_year = ?,
                genre = ?
                content_rating=COALESCE(?,content_rating)
            WHERE movie_id = ?
        """, (title, release_year, genre, movie_id))
        connection.commit()
        return cursor.rowcount
    finally:
        connection.close()
#deleting movies from the catalog
def delete_movie(movie_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM movies
            WHERE movie_id = ?""", (movie_id,))
        connection.commit()
        return cursor.rowcount
    finally:
        connection.close()
#delete movie from user collection, and not the shared movie catalog
def remove_from_watchlist(user_id,movie_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            DELETE FROM watch_history
            WHERE user_id =?
            AND movie_id=?
        """, (user_id, movie_id))
        connection.commit()
        return cursor.rowcount
    finally:
        connection.close()
# Purpose: Save a user's star rating, review, watched status,
# favorite status, and the date they watched a movie.       
def update_watch_history (user_id, movie_id,rating,watched,date_watched, review,favorite):
    if rating is not None and not 1 <= rating <=5:
        raise ValueError("Star rating must be between 1 and 5.")
    if watched not in (0,1) or favorite not in (0,1):
        raise ValueError("Watched and favorite must be 0 or 1")
    if watched ==0:
        date_watched = None
    if date_watched:
        date_watched = date.fromisoformat(date_watched).isoformat()
    add_to_watchlist(user_id,movie_id)
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE watch_history
            SET rating = ?,
                watched = ?,
                date_watched = ?,
                review = ?,
                favorite = ?
            WHERE user_id = ?
            AND movie_id = ?
        """, (rating, watched, date_watched, review, favorite, user_id, movie_id))
        connection.commit()
        return cursor.rowcount
    finally:
        connection.close()

# Display the shared catalog or users personal collection. watchlist, watched movies or favorites
def display_movies(user_id=None, collection="all",results=None):
    if results is not None:
        movies=results
    elif user_id is None:
        movies=get_movies()
    else:
        movies=get_user_movies(user_id)
        if collection=="watchlist":
            movies = [m for m in movies if m["watched"] == 0]
        elif collection == "watched":
            movies =[m for m in movies if m["watched"] ==1]
        elif collection == "favorites":
            movies = [m for m in movies if m["favorite"] == 1]
    if not movies:
        print("No movies found")
        return
    print("\n________MOVIES________")
    #movie display
    for movie in movies:
        print(
            f'ID: {movie["movie_id"]} | '
            f'{movie["title"]} ({movie["release_year"]}) | '
            f'{movie["genre"]}'
        )
        if user_id is not None:
            rating = movie["rating"]
            if rating is None:
                print("Star rating: Not Rated")
            else:
                stars = "★" * int(rating)
                print(f"Star rating: {stars} ({rating}/5)")
            print(f'Watched:{"Yes" if movie["watched"] else "No"}')
            print(f'Favorite: {"Yes" if movie["favorite"] else "No"}')
            print(f'Date Watched: {movie["date_watched"] or "N/A"}')
            print(f'Review: {movie["review"] or "No review"}')
        print("____________________________________")
    print(f"Total Movies{len(movies)}")
#User to correct existing movie info
def edit_movie_prompt():
    display_movies()
    try: 
        movie_id =int(input("Movie ID to edit:"))
        movie= get_movie(movie_id)
        if movie is None:
            print("Sorry. Movie not found.")
            return
        title = input(f'Title[{movie["title"]}]:').strip() or movie["title"]
        year = input(f'Year[{movie["release_year"]}]:').strip() or movie["release_year"]
        genre = input(f'Genre[{movie["genre"]}]:').strip() or movie["genre"]
        update_movie(movie_id,title,int(year),genre)
        print("Movie  updated successfully!")
    except (ValueError, sqlite3.IntegrityError) as error:
        print(f"Unable to update movie: {error}")
#Allow the user to delete movie info if they no longer need or want it. 
def delete_movie_prompt():
    display_movies()
    try:
        movie_id=int(input("Movie ID you would like to delete:"))
        movie=get_movie(movie_id)
        if movie is None:
            print("Sorry movie not found.")
            return
        print(f"Delete {movie['title']}?")
        print("This will delete from all collections.")
        confirm =input(f"Confirm {movie['title']}? deletion(y/n):")
        if confirm.strip().lower() == 'y':
            delete_movie(movie_id)
            print("Movie Removed from collection.")
    except (ValueError,sqlite3.IntegrityError)as error:
        print(f"unable to delete movie{error}")
    # Purpose: Allow a user to rate or review a movie.
    # Input information using the movie ID, such as favorite, watched, star rating, or review.
def rate_movie_prompt(user_id):
    display_movies()
    try:
        movie_id = int(input("Please input a movie ID to rate or review a movie: "))
        if get_movie(movie_id) is None:
            print("Movie not found.")
            return
        existing = next(
            (m for m in get_user_movies(user_id)
             if m["movie_id"] == movie_id),
            None
        )
        old_rating = existing["rating"] if existing else None
        rating_input = input(
            f"Star rating 1 to 5 [{old_rating}] (input 0 to clear):"
        ).strip()
        rating = old_rating
        if rating_input:
            rating = float(rating_input)
            if rating == 0:
                rating = None
        old_review = existing["review"] if existing else ""
        review = input(
            f"Review [{old_review or 'None'}]:"
        ).strip() or old_review

        old_watched = existing["watched"] if existing else 0
        old_favorite = existing["favorite"] if existing else 0

        watched_input = input(
            f"Watched (1=Yes, 0 = No) [{old_watched}]:"
        ).strip()
        favorite_input = input(
            f"Favorite (1=Yes, 0 = No) [{old_favorite}]:"
        ).strip()
        watched = int(watched_input) if watched_input else old_watched
        favorite = int(favorite_input) if favorite_input else old_favorite
        date_watched = existing["date_watched"] if existing else None
        if watched == 1:
            default_date = date_watched or date.today().isoformat()
            date_watched = input(
                f"Date watched YYYY-MM-DD [{default_date}]:"
            ).strip() or default_date
        else:
            date_watched = None

        update_watch_history(
            user_id, movie_id, rating, watched, date_watched, review, favorite
        )
        print("Personal movie information saved.")
    except (ValueError, sqlite3.IntegrityError) as error:
        print(f"Unable to save movie information: {error}")
            
# Purpose: remove a movie from the personal collection of a user.
def remove_movie_prompt(user_id):
    display_movies()
    try:
        movie_id = int(input("Enter movie ID to remove: "))
        confirm = input("Remove from your personal collection? (y/n): ")
        removed = False
        if confirm.strip().lower() == 'y':
            removed = remove_from_watchlist(user_id, movie_id)
        if removed:
            print("Movie removed from your collection.")
        else:
            print("Movie not found in your collection")
    except ValueError:
        print("Please enter a valid movie ID.")
# Purpose: Search the catalog or personal collection using sort and filter preferences.
def search_movies(
    user_id=None,
    title="",
    genre="",
    year=None,
    min_rating=None,
    sort_by="title",
    collection="all",
):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        parameters = []
        # No user catalog search.
        if user_id is None:
            query = """
                SELECT m.movie_id, m.title,
                       m.release_year, m.genre, m.content_rating
                FROM movies AS m
                WHERE 1 = 1
            """
        # User catalog search.
        else:
            query = """
                SELECT m.movie_id, m.title,
                       m.release_year, m.genre, m.content_rating, wh.rating,
                       wh.watched, wh.favorite, wh.date_watched,
                       wh.review
                FROM movies AS m
                LEFT JOIN watch_history AS wh
                    ON m.movie_id = wh.movie_id
                    AND wh.user_id = ?
                WHERE 1 = 1
            """

            parameters.append(user_id)
        if user_id is None and collection !="all":
            raise ValueError("Select a user to filter personal movies.")
        # Only show results for the personal collection.
        if collection == "personal":
            query += " AND wh.entry_id IS NOT NULL"
        elif collection == "watchlist":
            query += " AND wh.watched = 0"
        elif collection == "watched":
            query += " AND wh.watched = 1"
        elif collection == "favorites":
            query += " AND wh.favorite = 1"
        # Search for partial matches.
        if title:
            query += " AND m.title LIKE ?"
            parameters.append(f"%{title}%")
        if genre:
            query += " AND m.genre = ? COLLATE NOCASE"
            parameters.append(genre)
        if year is not None:
            query += " AND m.release_year = ?"
            parameters.append(year)
        if min_rating is not None:
            if user_id is None:
                raise ValueError("Select a user to filter by star ratings.")
            query += " AND wh.rating >= ?"
            parameters.append(min_rating)
        # Allow predefined sorting.
        sorting = {
            "title": "m.title ASC",
            "newest": "m.release_year DESC, m.title ASC",
            "oldest": "m.release_year ASC, m.title ASC",
            "genre": "m.genre ASC, m.title ASC",
        }
        if user_id is not None:
            sorting["rating"] = "wh.rating DESC, m.title ASC"
        query += " ORDER BY " + sorting.get(sort_by, "m.title ASC")
        cursor.execute(query, parameters)
        return cursor.fetchall()
    finally:
        connection.close()
# Purpose: Get search preferences from the user 
def search_movies_prompt(user_id):
    try:
        #no filter is applied if its blank
        title = input("Search title").strip()
        genre=input("Genre:").strip()
        year=input("Release year:").strip()
        rating=input("Star rating (1-5):").strip()
        year=int(year)if year else None
        rating=float(rating) if rating else None
        if rating is not None and not 1<=rating <= 5:
            raise ValueError("Star rating must be between 1 and 5.")
        print("Collections available: All, User, watchlist,watched, favorites") 
        collection=input("Collection [all]:").strip().lower()  
        collection = collection or "all"
        if collection not in(
            "all","personal", "watchlist","watched","favorites"
        ):
            raise ValueError("Invalid collection") 
        print("Sort options: title, newest, oldest, genre, star rating")
        sort_by =input("Sort by [title]:").strip().lower()
        sort_by =sort_by or "title"
        
        results=search_movies(
            user_id,title,genre,year,rating,sort_by,collection
        )
        display_movies(user_id,results=results)
    except ValueError as error:
        print(f'Invalid search:{error}')
# Purpose: Search for movies within a date range.
def get_movies_by_date (user_id,start_date,end_date):
    start_date = date.fromisoformat(start_date).isoformat()
    end_date = date.fromisoformat(end_date).isoformat()
    if start_date>end_date:
        raise ValueError("Start date must be before or equal to end date. ")
    connection =get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT m.movie_id, m.title,
            m.release_year, m.genre, m.content_rating,
            wh.rating, wh.watched, wh.favorite, wh.date_watched, wh.review
            FROM movies AS m
            JOIN watch_history AS wh
            ON m.movie_id=wh.movie_id
            WHERE wh.user_id =?
                AND wh.watched =1
                AND wh.date_watched BETWEEN ? AND ?
            ORDER BY wh.date_watched DESC
            """,(user_id,start_date,end_date))
        return cursor.fetchall()
    finally:
        connection.close()
# Purpose: Allow the user to view a date range.
def date_search_prompt(user_id):
    try:
        start_date = input("Start date YYYY-MM-DD:").strip()
        end_date=input("End date YYYY-MM-DD").strip()
        results = get_movies_by_date(
            user_id, start_date, end_date
        )
        display_movies(user_id, results=results)
    except ValueError as error:
        print(f"Invalid date range:{error}")
# Purpose: Movie statistics for the current user.
def get_statistics(user_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT COUNT(*) AS total,
            COUNT (CASE WHEN watched=1
                   THEN 1 END) AS watched,
             COUNT (CASE WHEN watched=0
                               THEN 1 END) AS watchlist,
            COUNT (CASE WHEN favorite=1
                               THEN 1 END) AS favorites,
            COUNT(rating) AS rated,
            ROUND(AVG(rating),2)AS average_rating
            
            FROM watch_history
            WHERE user_id =? 
             """, (user_id,))
        return cursor.fetchone()
    finally:
        connection.close()

# Purpose: Count the user's movies within each genre.
def get_genre_statistics(user_id):
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("""
            SELECT m.genre,
                   COUNT(*) AS total
            FROM movies AS m
            JOIN watch_history AS wh
                ON m.movie_id = wh.movie_id
            WHERE wh.user_id = ?
            GROUP BY m.genre
            ORDER BY total DESC, m.genre
        """, (user_id,))
        return cursor.fetchall()
    finally:
        connection.close()

# Purpose: Display the current user's movie statistics.
def display_statistics(user_id):
    stats = get_statistics(user_id)
    print("Movie statistics")
    print("________________")
    print(f'Total Movies: {stats["total"]}')
    print(f'Watched Movies: {stats["watched"]}')
    print(f'Watchlist: {stats["watchlist"]}')
    print(f'Favorites: {stats["favorites"]}')
    print(f'Rated Movies: {stats["rated"]}')
    if stats["average_rating"] is None:
        print("Average star rating: Not rated")
    else:
        print(f'Average star rating: {stats["average_rating"]}/5')
    print("Genre Statistics")
    print("________________")
    genres = get_genre_statistics(user_id)
    if not genres:
        print("No movies in your collection.")
    for genre in genres:
        print(f'{genre["genre"]}: {genre["total"]} movies')
