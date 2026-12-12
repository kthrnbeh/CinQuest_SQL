# Purpose: Use a graphical interface to interact with CineQuest.
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import sqlite3
from datetime import date
import movies
from users import create_user

# Purpose: Design the window.
class CineQuestApp:
    def __init__(self, root, user_id):
        self.root = root
        self.user_id = user_id
        self.selected_movie_id = None
        self.collection = "all"
        self.root.title("CineQuest Movies")
        self.root.geometry("1150x850")
        self.root.minsize(950, 800)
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
        # Purpose: Add buttons for the movie collection.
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

        # Search controls.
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
        ttk.Label(search_frame, text="Rating").pack(side="left")
        ttk.Entry(
            search_frame,
            textvariable=self.search_rating,
            width=5,
        ).pack(side="left", padx=4)

        # Allow the user to choose from a list.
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

        # Movie table.
        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=15, pady=8)
        columns = (
            "id", "title", "year", "genre", "rating", "watched", "favorites", "date"
        )
        # Display information rows and columns.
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
            ("rating", "Rating", 65),
            ("watched", "Watched", 75),
            ("favorite", "Favorite", 110),
        ]
        # Column headings and widths.
        for column, heading, width in headings:
            self.table.heading(column, text=heading)
            self.table.column(column, width=width)

        # Move the scroll bar to see movie lists.
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview,
        )
        self.table.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.table.pack(side="left", fill="both", expand=True)
        # Select a movie when it is selected.
        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_movie,
        )

        # Movie editing form.
        form = ttk.LabelFrame(
            self.root,
            text="Movie Info",
        )
        form.pack(fill="x", padx=15, pady=5)
        # Variables store the information if edited.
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
            ("Rating (1-5)", self.rating),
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
            ttk.Label(
                form,
                text="Review",
            ).grid(row=0, column=3, sticky="w")
            self.review = tk.Text(form, height=5, width=38)
            self.review.grid(
                row=1, column=3, rowspan=4, padx=5, pady=3, sticky="nsew"
            )
            form.columnconfigure(3, weight=1)

        # Action buttons.
        actions = ttk.Frame(self.root)
        actions.pack(fill="x", padx=15, pady=5)
        buttons = [
            ("Add Movie", self.add_movie),
            ("Edit Movie", self.edit_movie),
            ("Delete Movie", self.delete_movie),
            ("Add to Watchlist", self.add_watchlist),
            ("Save Rating", self.save_personal),
            ("Remove from Collection", self.remove_movie),
            ("Clear Form", self.clear_form),
            ("Date Range", self.date_search),
        ]
        for label, function in buttons:
            ttk.Button(
                actions,
                text=label,
                command=function,
            ).pack(side="left", padx=2, pady=3)

        # Statistics.
        stats_frame = ttk.LabelFrame(
            self.root,
            text="Movie Statistics",
        )
        stats_frame.pack(fill="x", padx=15, pady=5)
        self.stats_text = tk.StringVar()
        ttk.Label(
            stats_frame,
            textvariable=self.stats_text,
            wraplength=1000,
        ).pack(pady=5)
#retrieve and display movie info

#decide what collection were currently using
def change_collection(self,collection):
    self.collection = collection
    self.refresh_movies()
def refresh_movies(self):
    try:
        year =self.search_year.get().strip()
        rating=self.search_rating.get().strip()
        year=int(year) if year else None
        rating=float(rating)if rating else None
        if rating is None and not 1<=rating<=5:
            raise ValueError("Rating must be (1-5)")
        results=movies.search_movies(
            user_id=self.search_id,
            title=self.search.title.get().strip()
            genre=self.search_genre.get().strip()
            year=year,
            min_rating= rating,
            sort_by=self.sort_by=.get(),
            collection=self.collection
        )
        #Database records
        self.display_results(results)
        #update statistics 
        self.refresh_statistics()
    except (ValueError,sqlite3.Error) as error:
        messagebox.showerror("Search Error",str(error))
        
    #Display results in the movie table
    def display_results(self,results):
        for row in self.table.get_children():
            self.table.delete(row)
        
        self.clear_form()
        #find movies without ratings 
        for movie in results:
            rating =movie["rating"]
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
                    "Yes" if movie["watched"] else "No"
                    "Yes" if movie["favorite"] else "No"
                    movie["date_watched"] or ""           
                    
            )
            
        )
        # Create an edit form when the user selects a movie
        def select_movie(self,event=None):
            select=self.table.selection()
            if not selected:
                return
            values=self.table.item(selected[0], 'values')
            self.selected_movie_id=int(values[0])
            movie=movies.get_movie(self.selected_movie_id)
            
            if movie is None:
                self.clear_form()
                return
            
            self.title.set(movie["title"])
            self.year.set(str(movie["release_year"]))
            self.genre.set(movie["genre"])

            #Users personal record 
            personal =  next(
                (m for m in movies.get_user_movies(self.user_id) if m["movie_id"]== self.selected_movie_id), None
            )
            
            self.review.delete("1.0","end")
            #make rating into text
            if personal is not None:
                rating = personal['rating']
                self.rating.set(""if rating is None else str(rating))
                self.watched.set(personal["watched"])
                self.favorite.set(personal["favorite"])
                self.date_watched.set(personal["date_watched"] or "")
                self.review.insert("1.0",personal["review"] or "")
            else:
                self.rating.set("")
                self.watched.set(0)
                self.favorite.set(0)
                self.date_watched.set("")
    #clear the editing feilds not the database
    def clear_form(self):
        self.selected_movie_id = None
        self.title.set("")
        self.year.set("")
        self.genre.set("")
        self.rating.set("")
        self.date_watched.set("")
        self.watched.set(0)
        self.favorite.set(0)
        self.review.delete("1.0","end")
        
        selected= self.table.selection()
        if selected:
            self.table.selection_remove(*selected)
    #Remove seaerch filters and load current collection
    def reset_search(self):
        self.search_title.set("")
        self.search_genre.set("")
        self.search_year.set("")
        self.search_rating.set("")
        self.sort_by.set("title")
        
        self.refresh_movies()
        
    #retrieve and display statistics
    def refresh_statistics (self):
        stats=movies.get_statistics(self.user_id)
        average=stats["average_rating"]
        if average is None:
            average="N/A"
            
        genre=movies.get_genre_statistics(self.user_id)
        genre_text= "," .join(
            f'{g["genre"]}: {g["total"]}' for g in genre
        )
        #Updated text in the statistic area
        self.stat_text.set(
            f"Total:{stats["total"]} |"
            f"Watched:{stats["watched"]} |"
            f"Watchlist:{stats["watchlist"]} |"
            f"Favorites:{stats["favorites"]} |"
            f"Rated:{stats["rated"]} |"
            f"Average:{average} \n"
            f"Genre:{genre_text or "No movies yet"} "
        )
    #New movie adder
    def add_movie(self):
        try.movies.add_movie(
            self.title.get()
            int(self.year.get())
            self.genre.get()
        )
        messagebox.showinfo("Success","Added new Movie")
        self.collection ='all'
        self.reset_search()
        
        except(ValueError,sqlite3.Error)as error:
            messagebox.showerror("Unable to add movie",str(error))
    
    #Correct an existing Movie information
    def edit_movie(self):
        if self.selected_movie_id is None:
            messagebox.showwarning("Please select Movie", "Select a movie first")
            return
        try:
            movies.update_movie(
                self.selected_movie_id,
                self.title.get()
                int(self.year.get()),
                self.genre.get()
            )
            messagebox.showinfo("Success","Movie updated!")
            self.refresh_movies()
        except(ValueError,sqlite3.Error)as error:
            messagebox.showerror("Unable to Edit Movie",str(error))
            
#Delete from the main catalog
def delete_movie(self):
    if self.seleted_movie_id is None:
        messagebox.showwarning("Select Movie", "Select a movie first")
        return
    confimed=messagebox.askyesno("Confirm Deletion:", "Delete this movie and all its personal records for All users?")
    if confirmed:
        try:
            movies.delete_movie(self.selected_movie_id) 
            self.refresh_movies()
        except(ValueError,sqlite3.Error)as error:
                    messagebox.showerror("Deletion Error",str(error))
                   
def add_watchlist(self):
    if self.selected_movie_id is None:
        messagebox.showwarning("Select movie", "Select a movie first.")
        return
    try:
        added= movies.add_to_watchlist(
            self.user_id,
            self.selected_movie_id
        )
        if added:
            messagebox.showinfo("Success.", "Added to your personal collection!")
        else:
            messagebox.showinfo("This movie already exists","Movie is already tracked.")
            self.refresh_movies()
    except(ValueError,sqlite3.Error)as error:
                messagebox.showerror(" To Watchlist Error",str(error))
#Save user review, rating, favorites and if they have watched it status.
def save_personal(self):
    messagebox.showwarning("Select movie", "Select a movie first.")
            return
        try:
            rating=self.rating.get().strip()
            rating=float(rating) if rating else None
            watched=self.watched.get()
            watched_date=self.date_watched.get().strip()
            if watched == 1 and not watched_date:
                watched_date=date.today().isoformat()
            if watched==0:
                watched_date =None
            review = self.review.get("1.0","end-1c")
            movies.update_watch_history(
                self.user_id,
                self.selected_movie_id,
                rating,
                watched,
                watched_date,
                review,
                self.favorite.get()
            )
            messagebox.showinfo("Success!", "Personal info updated.")
            self.refresh_movies()
        except(ValueError,sqlite3.Error)as error:
                        messagebox.showerror(" Unable to save info",str(error))
#remove movie from your personal collection watchlist
def remove_movie(self):
    if self.selected_movie_id is None:
            messagebox.showwarning("Select movie", "Select a movie first.")
            return
    confimed=messagebox.askyesno("Confirm Deletion:", "Delete this movie and all its personal records for All users?")
        if confirmed:
            try:
                movies.remove_from_watchlist(
                    self.user_id,
                    self.selected_movie_id
                    ) 
                if not removed:
                    messagebox.showinfo(
                        "Not Found",
                        "Movie was not part of your personal collection"
                    )
                self.refresh_movies()
            except(ValueError,sqlite3.Error)as error:
                        messagebox.showerror("Deletion Error",str(error))
    #Search through personal movies using a date range
    def date_search(self):
        start = simpledialog.askstring(
            "Viewing Dates", "Start date(YYYY-MM-DD):"
        )
        if start is None:
            return
        end=simpledialog.askstring(
            "Viewing Dates", "End date(YYYY-MM-DD)"
        )
        if end is None:
              return
        try:
            results = movies.get_movies_by_date(
                self.user_id, start.strip(), end.strip()
            )
            self.display_results(results)
        except(ValueError,sqlite3.Error)as error:
             messagebox.showerror("Date Error",str(error))

#Allow another user to open their personal collection
def switch_user(self):
    username=simpledialog.askstring(
        "Switch User", "Enter your name:"
    )
    if username is None:
        return
    try:
        self.user_id= create_user(username)
        self.root.title(f"CineQuest-{username.strip()}")
        self.collection ="all"
        self.reset_search()
    except(ValueError,sqlite3.Error)as error:
                 messagebox.showerror("User Error",str(error))

#Start the interface and get the user
def start_interface(user_id):
    root =tk.TK()
    app=CineQuestApp(root,user_id)
    root.mainloop()
