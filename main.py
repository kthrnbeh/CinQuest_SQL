# Purpose: Start the application.
from database import initialize_database
from interface import start_interface
from users import select_user
from movies import (
    add_movie_prompt,
    add_movie_watchlist_prompt,
    seed_movies,
    display_movies,
    edit_movie_prompt,
    delete_movie_prompt,
    remove_movie_prompt,
    rate_movie_prompt,
    search_movies_prompt,
    date_search_prompt,display_statistics
)


# Display the menu application options.
def show_menu():
    print("Menu:")
    print("1. Add a movie")
    print("2. View all movies")
    print("3. Edit a movie")
    print("4. Delete a movie")
    print("5. Add new movie to watchlist")
    print("6. view my personal collection")
    print("7. view my watchlist")
    print("8.view my watched movies")
    print("9. View my favorites ")
    print("10. Rate, review and update a movie")
    print("11. Remove a movie from my collection")
    print("_______")
    print("12. switch user")
    print("13. Search, filter and sort movies")
    print("14.Search by viewing date")
    print("15.View my movie stats ")
    print("16.Open graphical interface")
    print("17.Exit")
def main():

    initialize_database()
    seed_movies()
    print("________________________________")
    print("CineQuest Movies Info, AND MORE")
    print("________________________________")
    print("Star ratings, thoughts, and genre")
    current_user_id = select_user()
    while True:
        show_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_movie_prompt()
        elif choice == "2":
            display_movies()
        elif choice == "3":
            edit_movie_prompt()
        elif choice == "4":
            delete_movie_prompt()
        elif choice == "5":
            display_movies()
            add_movie_watchlist_prompt(current_user_id)
        elif choice == "6":
            display_movies(current_user_id)
        elif choice == "7":
            display_movies(current_user_id,"watchlist")
        elif choice == "8":
            display_movies(current_user_id,'watched')
        elif choice == "9":
            display_movies(current_user_id,"favorites")
        elif choice == "10":
            rate_movie_prompt(current_user_id)
        elif choice == "11":
            remove_movie_prompt(current_user_id)
        elif choice == "12":
            current_user_id = select_user()
        elif choice == "13":
            search_movies_prompt(current_user_id)
        elif choice=="14":
            date_search_prompt(current_user_id)
        elif choice=="15":
            display_statistics(current_user_id)
        elif choice=="16":
            start_interface(current_user_id)
        elif choice=="17":
            print("Thanks for using CineQuest!")
            break
        else:
            print("Invalid choice. Try again.")
    
        
    



# This should start the file when it is run.
if __name__ == "__main__":
    main()
