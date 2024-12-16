from reciverbot import conn, logger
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
    except sqlite3.IntegrityError:
        logger.error("This user ID already exists in the database!")
    except Exception as e:
        logger.error(f"An error occurred: {e}")
    finally:
        cur.close()


def insert_account(country_code : str, phone_number : str, session_string : str, proxy_id : int):
    sql = 'INSERT INTO accounts (range, phone_number, session_string, proxy) VALUES (?, ?, ?, ?)'
    values = (country_code, phone_number, session_string, proxy_id)
    cur = conn.cursor()

    try:
        cur.execute(sql, values)
        conn.commit()
    except sqlite3.IntegrityError:  
        logger.error("This account already exists in the database!")
    except Exception as e:
        logger.error(f"An error occurred: {e}")
    finally:
        cur.close()