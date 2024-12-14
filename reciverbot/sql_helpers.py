from reciverbot import conn

def get_admin_list() -> list:
    """Returns a list of admin ids"""
    admin_list = []
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM admins")
    for row in cursor.fetchall():
        admin_list.append(row[0])
    return admin_list