#Purpose: Start the application
from database import initialize_database
from user import select_user
from movies import (add_movie_prompt, add_movie_watchlist_prompt,seed_movies)


#Displaying the menu application options
def show_menu():
    print("Menu:")
    print("1.Add a movie")
    print("2.add movie to my watchlist")
    print("3.Switch User")
    print("4. Exit")
def main():
    initialize_database()
    seed_movies()
    print("________________________________")
    print("CineQuest Movies Info, AND MORE")
    print("________________________________")
    print("ratings, thoughts, and genre")
current_user_id =select_user()
while True:
    show_menu()
    choice = int(input("Choose an option:"))
    if choice == "1":
        add_movie_prompt()
    elif choice == "2":
        add_movie_watchlist_prompt(current_user_id)
    elif choice == "3":
        current_user_id=select_user()
    elif choice == "4":
        print("Thank you for using CineQuest!")
        break
    else:
        print("invalid choice try again.")
    
        
    



#this should start the file when its run
if __name__ == "__main__":
    main()
