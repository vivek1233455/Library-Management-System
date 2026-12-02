
from database import get_connection
from datetime import date, timedelta


# =====================================
# 1. ISSUE BOOK
# =====================================

def issue_book():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        # Start Transaction
        conn.start_transaction()

        print("\n========== ISSUE BOOK ==========")

        # Step 1: Get Member ID
        member_id = int(input("Enter Member ID: "))

        # Step 2: Validate Member
        sql_member = """
            SELECT member_id, member_name
            FROM members
            WHERE member_id = %s
        """

        cursor.execute(sql_member, (member_id,))

        member = cursor.fetchone()

        if member is None:

            print("Error: Member Not Found!")

            conn.rollback()
            return

        print("\nMember Found!")
        print("Member ID:", member[0])
        print("Member Name:", member[1])

        # Step 3: Get Book ID
        book_id = int(input("\nEnter Book ID: "))

        # Step 4: Check Book Availability
        # FOR UPDATE locks the selected book row
        # until the transaction is completed.

        sql_book = """
            SELECT book_id, book_name, available_quantity
            FROM books
            WHERE book_id = %s
            FOR UPDATE
        """

        cursor.execute(sql_book, (book_id,))

        book = cursor.fetchone()

        if book is None:

            print("Error: Book Not Found!")

            conn.rollback()
            return

        book_name = book[1]
        available_quantity = book[2]

        print("\nBook Found!")
        print("Book Name:", book_name)
        print("Available Quantity:", available_quantity)

        # Step 5: Check Available Quantity

        if available_quantity <= 0:

            print("\nSorry! Book is Not Available.")

            conn.rollback()
            return

        # Step 6: Calculate Issue Date and Due Date

        issue_date = date.today()

        due_date = issue_date + timedelta(days=14)

        print("\nIssue Date:", issue_date)
        print("Due Date:", due_date)

        # Step 7: Insert Issue Transaction

        sql_issue = """
            INSERT INTO issue_return
            (book_id, member_id, issue_date, due_date, late_fee, status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            book_id,
            member_id,
            issue_date,
            due_date,
            0.00,
            "Issued"
        )

        cursor.execute(sql_issue, values)

        transaction_id = cursor.lastrowid

        # Step 8: Update Available Quantity

        sql_update = """
            UPDATE books
            SET available_quantity = available_quantity - 1
            WHERE book_id = %s
              AND available_quantity > 0
        """

        cursor.execute(sql_update, (book_id,))

        if cursor.rowcount != 1:
            raise Exception("Book quantity update failed.")

        # Step 9: Save All Changes

        conn.commit()

        print("\n================================")
        print("       BOOK ISSUED SUCCESSFULLY")
        print("================================")

        print("Transaction ID:", transaction_id)
        print("Member Name:", member[1])
        print("Book Name:", book_name)
        print("Issue Date:", issue_date)
        print("Due Date:", due_date)
        print("Remaining Books:", available_quantity - 1)

    except ValueError:

        if conn.is_connected():
            conn.rollback()

        print("Error: Please Enter Valid Numeric IDs!")

    except Exception as e:

        if conn.is_connected():
            conn.rollback()

        print("Issue Book Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# =====================================
# 2. ISSUE BOOK MENU
# =====================================

def issue_books_menu():

    while True:

        print("\n================================")
        print("        ISSUE BOOK MANAGEMENT")
        print("================================")

        print("1. Issue Book")
        print("2. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":

            issue_book()

        elif choice == "2":

            print("Exiting Issue Book Management...")
            break

        else:

            print("Invalid Choice! Please Try Again.")


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    issue_books_menu()
