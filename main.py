
# Import all module menu functions

from books import books_menu
from members import members_menu
from issue_books import issue_books_menu
from return_books import return_books_menu
from reports import reports_menu


# -----------------------------------------
# Main Menu
# -----------------------------------------

def main_menu():

    while True:

        print("\n")
        print("=" * 45)
        print("       LIBRARY MANAGEMENT SYSTEM")
        print("=" * 45)

        print("1. Book Management")
        print("2. Member Management")
        print("3. Issue Books")
        print("4. Return Books")
        print("5. Library Reports")
        print("6. Exit")

        print("=" * 45)

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":

            books_menu()

        elif choice == "2":

            members_menu()

        elif choice == "3":

            issue_books_menu()

        elif choice == "4":

            return_books_menu()

        elif choice == "5":

            reports_menu()

        elif choice == "6":

            print("\nThank You for Using Library Management System!")
            print("Application Closed Successfully.")
            break

        else:

            print("\nInvalid Choice!")
            print("Please Enter a Number Between 1 and 6.")


# -----------------------------------------
# Program Execution
# -----------------------------------------

if __name__ == "__main__":

    try:
        main_menu()

    except KeyboardInterrupt:
        print("\n\nApplication Interrupted by User.")
        print("Thank You!")