
from database import get_connection
import re


# =====================================
# 1. REGISTER NEW MEMBER
# =====================================

def register_member():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        print("\n========== MEMBER REGISTRATION ==========")

        member_name = input("Enter Member Name: ").strip()
        email = input("Enter Email: ").strip()
        phone = input("Enter Phone Number: ").strip()
        address = input("Enter Address: ").strip()

        # Input Validation

        if not member_name or not email or not phone or not address:
            print("Error: All fields are required!")
            return

        # Email Validation

        email_pattern = r'^[\w.-]+@[\w.-]+\.\w+$'

        if not re.match(email_pattern, email):
            print("Error: Invalid Email Address!")
            return

        # Phone Validation

        if not re.fullmatch(r'[0-9]{10}', phone):
            print("Error: Phone Number must contain 10 digits!")
            return

        # SQL Insert Query

        sql = """
            INSERT INTO members
            (member_name, email, phone, address)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            member_name,
            email,
            phone,
            address
        )

        cursor.execute(sql, values)

        conn.commit()

        print("\nMember Registered Successfully!")
        print("Member ID:", cursor.lastrowid)

    except Exception as e:

        if conn.is_connected():
            conn.rollback()

        print("Registration Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# =====================================
# 2. SEARCH MEMBER
# =====================================

def search_member():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        print("\n========== SEARCH MEMBER ==========")

        print("1. Search By Member ID")
        print("2. Search By Member Name")
        print("3. Search By Email")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":

            member_id = int(input("Enter Member ID: "))

            sql = """
                SELECT * FROM members
                WHERE member_id = %s
            """

            cursor.execute(sql, (member_id,))

        elif choice == "2":

            member_name = input("Enter Member Name: ").strip()

            sql = """
                SELECT * FROM members
                WHERE member_name LIKE %s
            """

            cursor.execute(
                sql,
                ("%" + member_name + "%",)
            )

        elif choice == "3":

            email = input("Enter Email: ").strip()

            sql = """
                SELECT * FROM members
                WHERE email = %s
            """

            cursor.execute(sql, (email,))

        else:

            print("Invalid Choice!")
            return

        records = cursor.fetchall()

        if records:

            columns = [desc[0] for desc in cursor.description]

            print("\n========== MEMBER DETAILS ==========")

            print("-" * 120)
            print(" | ".join(columns))
            print("-" * 120)

            for record in records:

                print(" | ".join(str(value) for value in record))

            print("-" * 120)

        else:

            print("Member Not Found!")

    except ValueError:

        print("Error: Please Enter a Valid Member ID!")

    except Exception as e:

        print("Search Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# =====================================
# 3. DISPLAY ALL MEMBERS
# =====================================

def display_members():

    conn = get_connection()

    if conn is None:
        return

    cursor = None

    try:
        cursor = conn.cursor()

        print("\n========== ALL REGISTERED MEMBERS ==========")

        sql = """
            SELECT * FROM members
            ORDER BY member_id
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        if records:

            columns = [desc[0] for desc in cursor.description]

            print("-" * 120)
            print(" | ".join(columns))
            print("-" * 120)

            for record in records:

                print(" | ".join(str(value) for value in record))

            print("-" * 120)

            print("Total Members:", len(records))

        else:

            print("No Members Registered Yet!")

    except Exception as e:

        print("Display Error:", e)

    finally:

        if cursor is not None:
            cursor.close()

        if conn.is_connected():
            conn.close()


# =====================================
# 4. MEMBER MANAGEMENT MENU
# =====================================

def members_menu():

    while True:

        print("\n================================")
        print("     MEMBER MANAGEMENT SYSTEM")
        print("================================")

        print("1. Register New Member")
        print("2. Search Member")
        print("3. Display All Members")
        print("4. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":

            register_member()

        elif choice == "2":

            search_member()

        elif choice == "3":

            display_members()

        elif choice == "4":

            print("Exiting Member Management...")
            break

        else:

            print("Invalid Choice! Please Try Again.")


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    members_menu()
