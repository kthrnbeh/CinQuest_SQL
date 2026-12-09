#Purpose: Start the application
from database import initialize_database

def main():
    initialize_database()
    print("________________________________")
    print("CineQuest Movies Info, AND MORE")
    print("________________________________")
    print("ratings, thoughts, and genre")
    


#this should start the file when its run
if __name__ == "__main__":
    main()
