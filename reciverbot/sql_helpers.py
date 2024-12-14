from reciverbot import conn
import sqlite3


def get_admin_list() -> list:
    """Returns a list of admin ids"""
    admin_list = []
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM admins")
    for row in cursor.fetchall():
        admin_list.append(row[0])
    return admin_list


#insert admin user id to data base 
def insert_admin(user_id):
    sql = 'INSERT INTO admins (user_id) VALUES (?)'
    values = (user_id,) 
    cur = conn.cursor()

    try:
        cur.execute(sql, values)
        conn.commit()
        print("User ID inserted successfully!")
    except sqlite3.IntegrityError:
        print("This user_id already exists in the database!")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        cur.close()


