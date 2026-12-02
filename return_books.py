
from database import get_connection
from datetime import date


# =====================================
# 1. RETURN BOOK
# =====================================

def return_book():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        # Start Database Transaction
        conn.start_transaction()

        print("\n========== RETURN BOOK ==========")

        # Step 1: Get Transaction ID

        transaction_id = int(input("Enter Transaction ID: "))

        # Step 2: Validate Transaction

        sql_transaction = """
            SELECT
                ir.transaction_id,
                ir.book_id,
                ir.member_id,
                ir.due_date,
                ir.status,
                b.book_name
            FROM issue_return ir

            INNER JOIN books b
            ON ir.book_id = b.book_id

            WHERE ir.transaction_id = %s
            FOR UPDATE
        """

        cursor.execute(sql_transaction, (transaction_id,))

        record = cursor.fetchone()

        if record is None:

            print("Error: Transaction Not Found!")

            conn.rollback()
            return

        # Step 3: Extract Transaction Details

        transaction_id = record[0]
        book_id = record[1]
        member_id = record[2]
        due_date = record[3]
        status = record[4]
        book_name = record[5]

        print("\nTransaction Found!")
        print("Transaction ID:", transaction_id)
        print("Book Name:", book_name)
        print("Member ID:", member_id)
        print("Due Date:", due_date)
        print("Status:", status)

        # Step 4: Check Transaction Status

        if status != "Issued":

            print("\nError: This Book Has Already Been Returned!")

            conn.rollback()
            return

        # Step 5: Generate Return Date

        return_date = date.today()

        print("\nReturn Date:", return_date)

        # Step 6: Calculate Late Days

        late_days = max(0, (return_date - due_date).days)

        # Step 7: Calculate Late Fee

        fee_per_day = 5

        late_fee = late_days * fee_per_day

        print("\n========== LATE FEE DETAILS ==========")

        print("Due Date:", due_date)
        print("Return Date:", return_date)
        print("Late Days:", late_days)
        print("Fee Per Day: Rs.", fee_per_day)
        print("Total Late Fee: Rs.", late_fee)

        # Step 8: Update Issue Return Table

        sql_return = """
            UPDATE issue_return

            SET return_date = %s,
                late_fee = %s,
                status = 'Returned'

            WHERE transaction_id = %s
              AND status = 'Issued'
        """

        values = (
            return_date,
            late_fee,
            transaction_id
        )

        cursor.execute(sql_return, values)

        if cursor.rowcount != 1:
            raise Exception("Return transaction update failed.")

        # Step 9: Increase Available Book Quantity

        sql_update = """
            UPDATE books

            SET available_quantity = available_quantity + 1

            WHERE book_id = %s
              AND available_quantity < quantity
        """

        cursor.execute(sql_update, (book_id,))

        if cursor.rowcount != 1:
            raise Exception("Book quantity update failed.")

        # Step 10: Save Database Changes

        conn.commit()

        print("\n================================")
        print("       BOOK RETURNED SUCCESSFULLY")
        print("================================")

        print("Transaction ID:", transaction_id)
        print("Book Name:", book_name)
        print("Return Date:", return_date)
        print("Late Days:", late_days)
        print("Late Fee: Rs.", late_fee)
        print("Book Quantity Updated Successfully!")

    except ValueError:

        if conn.is_connected():
            conn.rollback()

        print("Error: Please Enter a Valid Transaction ID!")

    except Exception as e:

        if conn.is_connected():
            conn.rollback()

        print("Return Book Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# =====================================
# 2. RETURN BOOK MENU
# =====================================

def return_books_menu():

    while True:

        print("\n================================")
        print("       RETURN BOOK MANAGEMENT")
        print("================================")

        print("1. Return Book")
        print("2. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":

            return_book()

        elif choice == "2":

            print("Exiting Return Book Management...")
            break

        else:

            print("Invalid Choice! Please Try Again.")


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    return_books_menu()
