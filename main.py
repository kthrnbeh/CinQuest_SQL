# Purpose: Start the application.
from database import initialize_database
from users import select_user
from movies import (add_movie_prompt, add_movie_watchlist_prompt, seed_movies)


# Display the menu application options.
def show_menu():
    print("Menu:")
    print("1. Add a movie")
    print("2. Add a movie to my watchlist")
    print("3. Switch user")
    print("4. Exit")

def main():

    initialize_database()
    seed_movies()
    print("________________________________")
    print("CineQuest Movies Info, AND MORE")
    print("________________________________")
    print("Ratings, thoughts, and genre")
    current_user_id = select_user()
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_movie_prompt()
        elif choice == "2":
            add_movie_watchlist_prompt(current_user_id)
        elif choice == "3":
            current_user_id = select_user()
        elif choice == "4":
            print("Thank you for using CineQuest!")
            break
        else:
            print("Invalid choice. Try again.")
    
        
    



# This should start the file when it is run.
if __name__ == "__main__":
    main()
