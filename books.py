
from database import get_connection


# =====================================
# 1. ADD NEW BOOK
# =====================================

def add_book():

    conn = get_connection()

    if conn is None:
        return

    try:
        cursor = conn.cursor()

        print("\n========== ADD NEW BOOK ==========")

        book_name = input("Enter Book Name: ").strip()
        author = input("Enter Author Name: ").strip()
        category = input("Enter Book Category: ").strip()
        quantity = int(input("Enter Book Quantity: "))

        # Input Validation
        if not book_name or not author or not category:
            print("Error: All book details are required.")
            return

        if quantity <= 0:
            print("Error: Quantity must be greater than zero.")
            return

        # SQL Insert Query
        sql = """
            INSERT INTO books
            (book_name, author, category, quantity, available_quantity)
            VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            book_name,
            author,
            category,
            quantity,
            quantity
        )

        cursor.execute(sql, values)

        conn.commit()

        print("\nBook Added Successfully!")
        print("Book ID:", cursor.lastrowid)

    except ValueError:
        print("Error: Please enter a valid numeric quantity.")

    except Exception as e:
        if conn.is_connected():
            conn.rollback()
        print("Error:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# =====================================
# 2. SEARCH BOOK
# =====================================

def search_book():

    conn = get_connection()

    if conn is None:
        return

    try:
        cursor = conn.cursor()

        print("\n========== SEARCH BOOK ==========")
        print("1. Search By Book ID")
        print("2. Search By Book Name")
        print("3. Search By Author")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":

            book_id = int(input("Enter Book ID: "))

            sql = """
                SELECT * FROM books
                WHERE book_id = %s
            """

            cursor.execute(sql, (book_id,))

        elif choice == "2":

            book_name = input("Enter Book Name: ").strip()

            sql = """
                SELECT * FROM books
                WHERE book_name LIKE %s
            """

            cursor.execute(sql, ("%" + book_name + "%",))

        elif choice == "3":

            author = input("Enter Author Name: ").strip()

            sql = """
                SELECT * FROM books
                WHERE author LIKE %s
            """

            cursor.execute(sql, ("%" + author + "%",))

        else:
            print("Invalid Choice!")
            return

        records = cursor.fetchall()

        if records:

            print("\n========== BOOK DETAILS ==========")

            columns = [desc[0] for desc in cursor.description]

            print("-" * 105)
            print(" | ".join(columns))
            print("-" * 105)

            for record in records:
                print(" | ".join(str(value) for value in record))

            print("-" * 105)

        else:
            print("Book Not Found!")

    except ValueError:
        print("Error: Please enter a valid Book ID.")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# =====================================
# 3. DISPLAY ALL BOOKS
# =====================================

def display_books():

    conn = get_connection()

    if conn is None:
        return

    try:
        cursor = conn.cursor()

        print("\n========== ALL BOOKS ==========")

        sql = """
            SELECT * FROM books
            ORDER BY book_id
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        if records:

            columns = [desc[0] for desc in cursor.description]

            print("-" * 105)
            print(" | ".join(columns))
            print("-" * 105)

            for record in records:
                print(" | ".join(str(value) for value in record))

            print("-" * 105)

        else:
            print("No Books Available!")

    except Exception as e:
        print("Error:", e)

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


# =====================================
# 4. BOOK MANAGEMENT MENU
# =====================================

def books_menu():

    while True:

        print("\n================================")
        print("      BOOK MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add New Book")
        print("2. Search Book")
        print("3. Display All Books")
        print("4. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            add_book()

        elif choice == "2":
            search_book()

        elif choice == "3":
            display_books()

        elif choice == "4":
            print("Exiting Book Management...")
            break

        else:
            print("Invalid Choice! Please Try Again.")


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":
    books_menu()