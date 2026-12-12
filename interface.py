#purpose: User a graphical way to interact with our Ciniquest 
import tkinter as tk 
from tkinter import ttk, messagebox,simpledialog
import sqlite3
from datetime import date 
import movies 
from users import create_user

#purpose:design the window 

class CineQuestApp:
    def __int__(self,root,user_id):
        self.root = root
        self.user_id = user_id
        self.selected_movie_id =None
        self.collection ='all'
        self.root.title("CineQuest Movies")
        self.root.geometry("1150X850")self.root.minsize(950,800)
        self.root.configure(bg="#202630")
        self.build_interface()
        self.refresh_movies()
#pupose:buttons and input fields on the window
def build_interface(self):
    style.ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview, rowheight=25, font("Arial",10)")
    style.configure(Treeview.Heading, font=("Arial",10,"bold"))
    tk.Label(
        self.root,
        text="CineQuest"
        font=("Georgia",20,"bold")
        bg="#202630"
        fg="#F1C76D"
    ).pack(pady=5)
    tk.Label(
        self.root,
        text="Movie Collection"
        bg="#202630"
        fg="white"
    ).pack(pady=3)
    navigation =ttk.Frame(self.root)
    navigation.pack(fill="x",padx=15,pady=8)   
    #purpose: buttons for movie collection
    collections=[
        ("Movie Catalog","all"),
        ("My Collection","personal"),
        (" TO Watchlist","watchlist"),
        ("Watched","watched"),
        ("Favorites","favorites"),
    ]   
    for label, collection in collections:
        ttk.Button(navigation, text=label,
                   command=lambda c=collection:self.change_collection(c)).pack(side="left",padx=4)
        ttk.Button(navigation, text="Switch User",
                   command=self.switch_user).pack(side="right", padx=4)

#search controls
search_frame=ttk.Frame(self.root)
search_frame.pack(fill='x',padx=15,pady=5)
self.search_title=tk.StringVar()
self.search_genre=tk.StringVar()
self.search_year=tk.StringVar()
self.search_rating=tk.StringVar()
self.sort_by=tk.StringVar(value="title")
ttk.Label(search_frame,text="Title").pack(side="left")
tk.Entry(
    search_frame,
    textvariable.search_title,
    width=18
).pack(side="left",padx=4)
ttk.Label (search_frame,text="Genre").pack(side="left")
ttk.Entry(
    search_frame,
    textvariable=self.search_genre,
    width=12
).pack(side="left",padx=4)
ttk.Label(search_frame, text="Year").pack(side="left")
ttk.Entry(
    search_frame,
    textvariable=self.search_year,
    width=6
).pack(side="left",padx=4)
ttk.Label(search_frame,text="Rating").pack(side="left")
ttk.Entry(
    search_frame,
    textvariable=self.search_rating,
    width=5
).pack(side="left",padx=4)

#user able to choose from a list
ttk.Combobox(
    search_frame,
    textvariable=self.sort_by,
    values=["title","newest","oldest","genre","rating"],
    state="readonly",
    width=9
).pack(side ="left",padx=5)
ttk.Button(
    search_frame,
    text="Search",
    command=self.refresh_movies
).pack(side="left",padx=4)
ttk.Button(
    search_frame,
    text="Reset",
    command=self.reset_search
).pack(side="left",padx=4)