# Purpose: Use a graphical interface to interact with CineQuest.
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
from datetime import date
import movies
from users import create_user


class CineQuestApp:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.selected_movie_id = None
        self.collection = "all"
        self.root.title("CineQuest Movies")
        self.root.geometry("1150x700")
        self.root.minsize(950, 600)
        self.root.configure(bg="#202630")
        self.build_interface()
        self.refresh_movies()

    # Purpose: Create buttons and input fields on the window.
    def build_interface(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=25, font=("Arial", 10))
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"))
        tk.Label(
            self.root,
            text="CineQuest",
            font=("Georgia", 20, "bold"),
            bg="#202630",
            fg="#F1C76D",
        ).pack(pady=5)
        tk.Label(
            self.root,
            text="Movie Collection",
            bg="#202630",
            fg="white",
        ).pack(pady=3)
        navigation = ttk.Frame(self.root)
        navigation.pack(fill="x", padx=15, pady=8)
        collections = [
            ("Movie Catalog", "all"),
            ("My Collection", "personal"),
            ("To Watchlist", "watchlist"),
            ("Watched", "watched"),
            ("Favorites", "favorites"),
        ]
        for label, collection in collections:
            ttk.Button(
                navigation,
                text=label,
                command=lambda c=collection: self.change_collection(c),
            ).pack(side="left", padx=4)
        ttk.Button(
            navigation,
            text="Switch User",
            command=self.switch_user,
        ).pack(side="right", padx=4)

        search_frame = ttk.Frame(self.root)
        search_frame.pack(fill="x", padx=15, pady=5)
        self.search_title = tk.StringVar()
        self.search_genre = tk.StringVar()
        self.search_year = tk.StringVar()
        self.search_rating = tk.StringVar()
        self.sort_by = tk.StringVar(value="title")
        ttk.Label(search_frame, text="Title").pack(side="left")
        tk.Entry(
            search_frame,
            textvariable=self.search_title,
            width=18,
        ).pack(side="left", padx=4)
        ttk.Label(search_frame, text="Genre").pack(side="left")
        ttk.Entry(
            search_frame,
            textvariable=self.search_genre,
            width=12,
        ).pack(side="left", padx=4)
        ttk.Label(search_frame, text="Year").pack(side="left")
        ttk.Entry(
            search_frame,
            textvariable=self.search_year,
            width=6,
        ).pack(side="left", padx=4)
        ttk.Label(search_frame, text="Star Rating").pack(side="left")
        ttk.Entry(
            search_frame,
            textvariable=self.search_rating,
            width=5,
        ).pack(side="left", padx=4)
        ttk.Combobox(
            search_frame,
            textvariable=self.sort_by,
            values=["title", "newest", "oldest", "genre", "rating"],
            state="readonly",
            width=9,
        ).pack(side="left", padx=5)
        ttk.Button(
            search_frame,
            text="Search",
            command=self.refresh_movies,
        ).pack(side="left", padx=4)
        ttk.Button(
            search_frame,
            text="Reset",
            command=self.reset_search,
        ).pack(side="left", padx=4)

        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=15, pady=8)
        columns = (
            "id", "title", "year", "genre", "rating", "watched", "favorite", "date"
        )
        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            height=8,
        )
        headings = [
            ("id", "ID", 45),
            ("title", "Movie Title", 290),
            ("year", "Year", 65),
            ("genre", "Genre", 110),
            ("rating", "Star Rating", 65),
            ("watched", "Watched", 75),
            ("favorite", "Favorite", 75),
            ("date","Date Watched",110)
        ]
        for column, heading, width in headings:
            self.table.heading(column, text=heading)
            self.table.column(column, width=width)
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview,
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.table.pack(side="left", fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.select_movie)

        form = ttk.LabelFrame(self.root, text="Movie Info")
        form.pack(fill="x", padx=15, pady=5)
        self.title = tk.StringVar()
        self.year = tk.StringVar()
        self.genre = tk.StringVar()
        self.rating = tk.StringVar()
        self.date_watched = tk.StringVar()
        self.watched = tk.IntVar(value=0)
        self.favorite = tk.IntVar(value=0)
        fields = [
            ("Title", self.title),
            ("Release Year", self.year),
            ("Genre", self.genre),
            ("Star Rating (1-5)", self.rating),
            ("Date (YYYY-MM-DD)", self.date_watched),
        ]
        for row, (label, variable) in enumerate(fields):
            ttk.Label(
                form, text=label
            ).grid(row=row, column=0, padx=5, pady=2, sticky="w")
            ttk.Entry(
                form,
                textvariable=variable,
                width=30,
            ).grid(row=row, column=1, padx=5, pady=2)
        ttk.Checkbutton(
            form,
            text="Watched",
            variable=self.watched,
        ).grid(row=0, column=2, padx=10)
        ttk.Checkbutton(
            form,
            text="Favorite",
            variable=self.favorite,
        ).grid(row=1, column=2, padx=10)
        ttk.Label(form, text="Review").grid(row=0, column=3, sticky="w")
        self.review = tk.Text(form, height=5, width=38)
        self.review.grid(
            row=1, column=3, rowspan=4, padx=5, pady=3, sticky="nsew"
        )
        form.columnconfigure(3, weight=1)

        actions = ttk.Frame(self.root)
        actions.pack(fill="x", padx=15, pady=5)
        buttons = [
            ("Add Movie", self.add_movie),
            ("Edit Movie", self.edit_movie),
            ("Delete Movie", self.delete_movie),
            ("Add to Watchlist", self.add_watchlist),
            ("Save Personal info", self.save_personal),
            ("Remove from Collection", self.remove_movie),
            ("New/Clear Form", self.clear_form),
            ("Date Range", self.date_search),
        ]
        for label, function in buttons:
            ttk.Button(
                actions,
                text=label,
                command=function,
            ).pack(side="left", padx=2, pady=3)

        stats_frame = ttk.LabelFrame(self.root, text="Movie Statistics")
        stats_frame.pack(fill="x", padx=15, pady=5)
        self.stats_text = tk.StringVar()
        ttk.Label(
            stats_frame,
            textvariable=self.stats_text,
            wraplength=1000,
        ).pack(pady=5)
#THe user switch between their catalog and the main catalog
    def change_collection(self, collection):
        self.collection = collection
        self.refresh_movies()
#Keeps the movies up to date
    def refresh_movies(self):
        try:
            year = self.search_year.get().strip()
            rating = self.search_rating.get().strip()
            year = int(year) if year else None
            rating = float(rating) if rating else None
            if rating is not None and not 1 <= rating <= 5:
                raise ValueError("Star rating must be between 1 and 5.")
            results = movies.search_movies(
                user_id=self.user_id,
                title=self.search_title.get().strip(),
                genre=self.search_genre.get().strip(),
                year=year,
                min_rating=rating,
                sort_by=self.sort_by.get(),
                collection=self.collection,
            )
            self.display_results(results)
            self.refresh_statistics()
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Search Error", str(error))
#takes the moves from my data and displays it.
    def display_results(self, results):
        for row in self.table.get_children():
            self.table.delete(row)
        self.clear_form()
        for movie in results:
            rating = movie["rating"]
            rating = "" if rating is None else rating
            self.table.insert(
                "",
                "end",
                values=(
                    movie["movie_id"],
                    movie["title"],
                    movie["release_year"],
                    movie["genre"],
                    rating,
                    "Yes" if movie["watched"] else "No",
                    "Yes" if movie["favorite"] else "No",
                    movie["date_watched"] or "",
                ),
            )
#allows user to select a movie from the table and auto fills it so they can view or edit it. 
    def select_movie(self, event=None):
        selected = self.table.selection()
        if not selected:
            return
        values = self.table.item(selected[0], "values")
        self.selected_movie_id = int(values[0])
        movie = movies.get_movie(self.selected_movie_id)
        if movie is None:
            self.clear_form()
            return
        self.title.set(movie["title"])
        self.year.set(str(movie["release_year"]))
        self.genre.set(movie["genre"])
        personal = next(
            (
                m
                for m in movies.get_user_movies(self.user_id)
                if m["movie_id"] == self.selected_movie_id
            ),
            None,
        )
        self.review.delete("1.0", "end")
        if personal is not None:
            rating = personal["rating"]
            self.rating.set("" if rating is None else str(rating))
            self.watched.set(personal["watched"])
            self.favorite.set(personal["favorite"])
            self.date_watched.set(personal["date_watched"] or "")
            self.review.insert("1.0", personal["review"] or "")
        else:
            self.rating.set("")
            self.watched.set(0)
            self.favorite.set(0)
            self.date_watched.set("")
#clears all the data
    def clear_form(self):
        self.selected_movie_id = None
        self.title.set("")
        self.year.set("")
        self.genre.set("")
        self.rating.set("")
        self.date_watched.set("")
        self.watched.set(0)
        self.favorite.set(0)
        self.review.delete("1.0", "end")
        selected = self.table.selection()
        if selected:
            self.table.selection_remove(*selected)
#clears the search preferences
    def reset_search(self):
        self.search_title.set("")
        self.search_genre.set("")
        self.search_year.set("")
        self.search_rating.set("")
        self.sort_by.set("title")
        self.refresh_movies()
#retrieves the statistics and puts them on the bottom of the window
    def refresh_statistics(self):
        stats = movies.get_statistics(self.user_id)
        average = stats["average_rating"]
        if average is None:
            average = "N/A"
        genres = movies.get_genre_statistics(self.user_id)
        genre_text = ", ".join(
            f'{genre["genre"]}: {genre["total"]}' for genre in genres
        )
        self.stats_text.set(
            f'Total: {stats["total"]} | '
            f'Watched: {stats["watched"]} | '
            f'Watchlist: {stats["watchlist"]} | '
            f'Favorites: {stats["favorites"]} | '
            f'Rated: {stats["rated"]} | '
            f'Average: {average}\n'
            f'Genre: {genre_text or "No movies yet"}'
        )
#These sections connect my Sql functions to buttons so I can add change and delete the info directly from the window
    def add_movie(self):
        try:
            movies.add_movie(
                self.title.get(),
                int(self.year.get()),
                self.genre.get(),
            )
            messagebox.showinfo("Success", "Added new movie")
            self.collection = "all"
            self.reset_search()
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Unable to add movie", str(error))

    def edit_movie(self):
        if self.selected_movie_id is None:
            messagebox.showwarning("Please select a movie", "Select a movie first")
            return
        try:
            movies.update_movie(
                self.selected_movie_id,
                self.title.get(),
                int(self.year.get()),
                self.genre.get(),
            )
            messagebox.showinfo("Success", "Movie updated!")
            self.refresh_movies()
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Unable to edit movie", str(error))

    def delete_movie(self):
        if self.selected_movie_id is None:
            messagebox.showwarning("Select movie", "Select a movie first")
            return
        confirmed = messagebox.askyesno(
            "Confirm deletion:",
            "Delete this movie and all its personal records for all users?",
        )
        if confirmed:
            try:
                movies.delete_movie(self.selected_movie_id)
                self.refresh_movies()
            except (ValueError, sqlite3.Error) as error:
                messagebox.showerror("Deletion error", str(error))
#allows user to take a movie in the catelog and add it to there own to watchlist
    def add_watchlist(self):
        if self.selected_movie_id is None:
            messagebox.showwarning("Select movie", "Select a movie first.")
            return
        try:
            added = movies.add_to_watchlist(
                self.user_id,
                self.selected_movie_id,
            )
            if added:
                messagebox.showinfo("Success", "Added to your personal collection!")
            else:
                messagebox.showinfo(
                    "This movie already exists",
                    "Movie is already tracked.",
                )
            self.refresh_movies()
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Watchlist error", str(error))
#allows users to be able to personalize the info 
    def save_personal(self):
        if self.selected_movie_id is None:
            messagebox.showwarning("Select movie", "Select a movie first.")
            return
        try:
            rating = self.rating.get().strip()
            rating = float(rating) if rating else None
            watched = self.watched.get()
            watched_date = self.date_watched.get().strip()
            if watched == 1 and not watched_date:
                watched_date = date.today().isoformat()
            if watched == 0:
                watched_date = None
            review = self.review.get("1.0", "end-1c")
            movies.update_watch_history(
                self.user_id,
                self.selected_movie_id,
                rating,
                watched,
                watched_date,
                review,
                self.favorite.get(),
            )
            messagebox.showinfo("Success!", "Personal info updated.")
            self.refresh_movies()
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Unable to save info", str(error))
# remove the movie from thier personal collection
    def remove_movie(self):
        if self.selected_movie_id is None:
            messagebox.showwarning("Select movie", "Select a movie first.")
            return
        confirmed = messagebox.askyesno(
            "Confirm deletion:",
            "Remove this movie from your personal collection?",
        )
        if confirmed:
            try:
                removed = movies.remove_from_watchlist(
                    self.user_id,
                    self.selected_movie_id,
                )
                if not removed:
                    messagebox.showinfo(
                        "Not found",
                        "Movie was not part of your personal collection",
                    )
                self.refresh_movies()
            except (ValueError, sqlite3.Error) as error:
                messagebox.showerror("Deletion error", str(error))
#allows useres to enter a date range to see watched movies in that period
    def date_search(self):
        start = simpledialog.askstring(
            "Viewing dates", "Start date (YYYY-MM-DD):"
        )
        if start is None:
            return
        end = simpledialog.askstring(
            "Viewing dates", "End date (YYYY-MM-DD):"
        )
        if end is None:
            return
        try:
            results = movies.get_movies_by_date(
                self.user_id, start.strip(), end.strip()
            )
            self.display_results(results)
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("Date error", str(error))
#Switch the user. 
    def switch_user(self):
        username = simpledialog.askstring(
            "Switch user", "Enter your name:"
        )
        if username is None:
            return
        try:
            self.user_id = create_user(username)
            self.root.title(f"CineQuest - {username.strip()}")
            self.collection = "all"
            self.reset_search()
        except (ValueError, sqlite3.Error) as error:
            messagebox.showerror("User error", str(error))

#opens the window/interface
def start_interface(user_id):
    root = tk.Tk()
    app = CineQuestApp(root, user_id)
    root.mainloop()
