
from database import get_connection


# -----------------------------------------
# Common Function: Display Data in Table
# -----------------------------------------

def display_table(headers, rows):

    if not rows:
        print("\nNo Records Found!")
        return

    # Calculate column widths
    widths = []

    for index, header in enumerate(headers):
        max_width = len(str(header))

        for row in rows:
            value = str(row[index]) if row[index] is not None else "NULL"
            max_width = max(max_width, len(value))

        widths.append(max_width)

    # Create separator
    separator = "+".join("-" * (width + 2) for width in widths)

    print("\n+" + separator + "+")
    print("|" + "|".join(
        f" {str(header):<{widths[index]}} "
        for index, header in enumerate(headers)
    ) + "|")
    print("+" + separator + "+")

    # Display records
    for row in rows:
        print("|" + "|".join(
            f" {str(value) if value is not None else 'NULL':<{widths[index]}} "
            for index, value in enumerate(row)
        ) + "|")

    print("+" + separator + "+")


# -----------------------------------------
# 1. Display Available Books
# -----------------------------------------

def display_available_books():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        sql = """
            SELECT
                book_id,
                book_name,
                author,
                category,
                quantity,
                available_quantity
            FROM books
            WHERE available_quantity > 0
            ORDER BY book_name
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        headers = [
            "Book ID",
            "Book Name",
            "Author",
            "Category",
            "Total Qty",
            "Available Qty"
        ]

        print("\n========== AVAILABLE BOOKS ==========")

        display_table(headers, records)

        print("\nTotal Available Book Records:", len(records))

    except Exception as e:
        print("Available Books Error:", e)

    finally:
        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# -----------------------------------------
# 2. Display Complete Transaction History
# -----------------------------------------

def transaction_history():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        sql = """
            SELECT
                ir.transaction_id,
                ir.member_id,
                m.member_name,
                ir.book_id,
                b.book_name,
                ir.issue_date,
                ir.due_date,
                ir.return_date,
                ir.late_fee,
                ir.status
            FROM issue_return ir

            INNER JOIN members m
                ON ir.member_id = m.member_id

            INNER JOIN books b
                ON ir.book_id = b.book_id

            ORDER BY ir.transaction_id DESC
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        headers = [
            "Transaction ID",
            "Member ID",
            "Member Name",
            "Book ID",
            "Book Name",
            "Issue Date",
            "Due Date",
            "Return Date",
            "Late Fee",
            "Status"
        ]

        print("\n========== COMPLETE TRANSACTION HISTORY ==========")

        display_table(headers, records)

        print("\nTotal Transactions:", len(records))

    except Exception as e:
        print("Transaction History Error:", e)

    finally:
        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# -----------------------------------------
# 3. Mini Statement of a Member
# -----------------------------------------

def mini_statement():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        member_id = int(input("\nEnter Member ID: "))

        # Check whether member exists
        sql_member = """
            SELECT member_id, member_name
            FROM members
            WHERE member_id = %s
        """

        cursor.execute(sql_member, (member_id,))

        member = cursor.fetchone()

        if member is None:
            print("\nError: Member Not Found!")
            return

        member_id, member_name = member

        print("\n========== MEMBER MINI STATEMENT ==========")
        print("Member ID:", member_id)
        print("Member Name:", member_name)
        print("-------------------------------------------")

        # Fetch latest 5 transactions
        sql = """
            SELECT
                ir.transaction_id,
                b.book_name,
                ir.issue_date,
                ir.due_date,
                ir.return_date,
                ir.late_fee,
                ir.status
            FROM issue_return ir

            INNER JOIN books b
                ON ir.book_id = b.book_id

            WHERE ir.member_id = %s

            ORDER BY ir.issue_date DESC,
                     ir.transaction_id DESC

            LIMIT 5
        """

        cursor.execute(sql, (member_id,))

        records = cursor.fetchall()

        headers = [
            "Transaction ID",
            "Book Name",
            "Issue Date",
            "Due Date",
            "Return Date",
            "Late Fee",
            "Status"
        ]

        display_table(headers, records)

        print("\nShowing Latest 5 Transactions.")

    except ValueError:
        print("\nError: Please Enter a Valid Member ID!")

    except Exception as e:
        print("Mini Statement Error:", e)

    finally:
        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# -----------------------------------------
# Main Reports Menu
# -----------------------------------------

def reports_menu():

    while True:

        print("\n====================================")
        print("       LIBRARY REPORTS MENU")
        print("====================================")
        print("1. Display Available Books")
        print("2. Display Transaction History")
        print("3. Member Mini Statement")
        print("4. Exit")
        print("====================================")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            display_available_books()

        elif choice == "2":
            transaction_history()

        elif choice == "3":
            mini_statement()

        elif choice == "4":
            print("\nExiting Reports Menu...")
            break

        else:
            print("\nInvalid Choice! Please Try Again.")


# -----------------------------------------
# Program Execution
# -----------------------------------------

if __name__ == "__main__":
    reports_menu()
