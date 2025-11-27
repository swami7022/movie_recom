try:
    
    from modules import *
    from termcolor import colored

except ImportError as error:
    print("\033[1;33m⚠️  Failed to import modules: \033[0m", error)

sep_line = "-" * 50

def main():

    # Correct SQLite path (Change to your actual .db file path)
    db_path = r"C:\Users\HP\movie\MovieDude\database\MovieDude.db"

    # Temporary user ID (since login system is optional)
    user_id = 1

    filter_watched = True
    filter_top_rank = True

    print(colored(sep_line, "cyan"))
    print("1 : Discover Movies Based on Your Activities\n2 : Find Similar Movies by Given Movie Title")

    while True:
        choice = input("\nEnter your choice: ")

        if choice == "1":
            print(colored(sep_line, "cyan"))
            recommender_movies(
                user_id,
                db_path,
                find_user_interests(db_path, user_id),
                filter_watched,
                filter_top_rank
            )
            break

        elif choice == "2":
            print(colored(sep_line, "cyan"))
            recommender_movies(
                user_id,
                db_path,
                find_by_title(db_path),
                filter_watched,
                filter_top_rank
            )
            break
        elif choice == "3":

            from modules.spark_engine import spark_recommend_movies

            ratings_csv = "database/ratings.csv"
            movies_csv = "database/movies.csv"

            spark_recommend_movies(ratings_csv, movies_csv, user_id)
            break

        

        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()

input(">>>")
