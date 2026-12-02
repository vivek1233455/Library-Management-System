
import mysql.connector

# Database Connection Function
def get_connection():

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="vicky@29",
            database="library_management"
        )

        if conn.is_connected():
            print("MySQL Database Connected Successfully!")

        return conn

    except mysql.connector.Error as e:
        print("Database Connection Error:", e)
        return None


# Test Database Connection
if __name__ == "__main__":

    conn = get_connection()

    if conn:
        print("Library Management System Database Ready!")

        conn.close()
        print("Database Connection Closed.")
