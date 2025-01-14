from reciverbot import conn, logger
import sqlite3


def get_admin_list(access_level : int = 1) -> list[int]:
    """Returns a list of admin ids"""
    admin_list = []
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM admins WHERE access_level >= ?", (access_level,))
    for row in cursor.fetchall():
        admin_list.append(row[0])
    return admin_list


#insert admin user id to data base 
def insert_admin(user_id, access_level):
    sql = 'INSERT INTO admins (user_id, access_level) VALUES (?, ?)'
    values = (user_id, access_level) 
    cur = conn.cursor()

    try:
        cur.execute(sql, values)
        conn.commit()
    except sqlite3.IntegrityError:
        logger.error("This user ID already exists in the database!")
    except Exception as e:
        logger.error(f"An error occurred insert admin: {e}")
        return "error"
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
        logger.error(f"An error occurred insert account: {e}")
        return "error"
    finally:
        cur.close()

def proxy_count():
    sql = 'SELECT COUNT(*) FROM proxies'
    cur = conn.cursor()

    try:
        result = cur.execute(sql).fetchone()
        return result[0]
    except Exception as e:
        logger.error(f"An error occurred proxy count: {e}")
        return "error"
    finally:
        cur.close()

        
def get_proxy():
    cur = conn.cursor()
    try:
        result = cur.execute('SELECT proxies.id, proxies.proxy FROM proxies LEFT JOIN accounts ON proxies.id = accounts.proxy GROUP BY proxies.id ORDER BY COUNT(accounts.id) ASC LIMIT 1').fetchone()
        if not result:
            return None
        if len(result[1].split(":")) == 2:
            proxy = {
                "scheme": "socks5",
                "hostname": result[1].split(":")[0],
                "port": int(result[1].split(":")[1]),
            }
        elif len(result[1].split(":")) == 4:
            proxy = {
                "scheme": "socks5",
                "hostname": result[1].split(":")[0],
                "port": int(result[1].split(":")[1]),
                "username": result[1].split(":")[2],
                "password": result[1].split(":")[3],
            }
        proxy_id = result[0]

        return (proxy_id, proxy)
    except Exception as e:
        logger.error(f"An error occurred get proxy: {e}")
        return "error"
    finally:
        cur.close()


def delete_proxy(proxy_id):
    cur = conn.cursor()
    try:
        cur.execute('DELETE FROM proxies WHERE id = ?', (proxy_id, ))
        conn.commit()
        return True
    except Exception as e:
        logger.error(f"An error occurred delete proxy: {e}")
        return "error"
    finally:
        cur.close()    

def select_proxy(proxy_id):
    cur = conn.cursor()
    try:
        result = cur.execute('SELECT proxy FROM proxies WHERE id = ?', (proxy_id, )).fetchone()
        if not result:
            return None
        return result[0]
    except Exception as e:
        logger.error(f"An error occurred select proxy: {e}")
    finally:
        cur.close()

def set_proxy(just_proxy_id=False):
    cur = conn.cursor()
    if just_proxy_id:
        sql = 'SELECT proxies.id FROM proxies LEFT JOIN accounts ON proxies.id = accounts.proxy GROUP BY proxies.id ORDER BY COUNT(accounts.id) ASC LIMIT 1'
        result = cur.execute(sql).fetchone()
        cur.close()
        return result
    sql = 'SELECT proxies.id, proxies.proxy FROM proxies LEFT JOIN accounts ON proxies.id = accounts.proxy GROUP BY proxies.id ORDER BY COUNT(accounts.id) ASC LIMIT 1'
    result = cur.execute(sql).fetchone()
    cur.close()
    return result

def update_account_proxy(proxy_id, session_string):
    sql = 'UPDATE accounts SET proxy = ? WHERE session_string = ?'
    values = (proxy_id, session_string)
    cur = conn.cursor()

    try:
        cur.execute(sql, values)
        conn.commit()
    except Exception as e:
        logger.error(f"An error occurred update account proxy: {e}")
    finally:
        cur.close()


def get_accounts(phone_number : bool= False) -> list[dict[str, str]]:
    cur = conn.cursor()
    account_list = []
    try:
        if phone_number:
            result = cur.execute('SELECT session_string, proxy, phone_number FROM accounts').fetchall()
            for account in result:
                account_list.append({"session_string": account[0], "proxy": account[1], "phone_number": account[2]})
        else:
            result = cur.execute('SELECT session_string, proxy FROM accounts').fetchall()
            for account in result:
                account_list.append({"session_string": account[0], "proxy": account[1]})
        return result
    except Exception as e:
        logger.error(f"An error occurred get accounts: {e}")
    finally:
        cur.close()

def get_account_proxy(proxy_id : int) -> dict[str, str]:
    """
    get account specific proxy

    Args:
        proxy_id (int): proxy id

    Returns:
        dict[str, str]: proxy
    """
    cur = conn.cursor()
    try:

        result = cur.execute('SELECT proxy FROM proxies WHERE id = ?', (proxy_id, )).fetchone()

        if not result:
            return None
        print(1)
        if len(result[0].split(":")) == 2:
            proxy = {
                "scheme": "socks5",
                "hostname": result[1].split(":")[0],
                "port": int(result[1].split(":")[1]),
            }
        elif len(result[0].split(":")) == 4:
            proxy = {
                "scheme": "socks5",
                "hostname": result[0].split(":")[0],
                "port": int(result[0].split(":")[1]),
                "username": result[0].split(":")[2],
                "password": result[0].split(":")[3],
            }
        return proxy
    except Exception as e:
        logger.error(f"An error occurred get account proxy: {e}")
    finally:
        cur.close()

def add_proxy(proxy : str) -> None:
    """
    add proxy to database

    Args:
        proxy (str): proxy
    """
    sql = 'INSERT INTO proxies (proxy) VALUES (?)'
    values = (proxy, )
    cur = conn.cursor()

    try:
        cur.execute(sql, values)
        conn.commit()
    except Exception as e:
        logger.error(f"An error occurred add proxy: {e}")
    finally:
        cur.close()

def delete_proxy(proxy : str, proxy_id=False) -> None:
    """
    delete proxy from database

    Args:
        proxy (str): proxy
        proxy_id (int, optional): proxy id. Defaults to False.
    """
    cur = conn.cursor()
    try:
        if proxy_id:
            cur.execute('DELETE FROM proxies WHERE id = ?', (proxy_id, ))
            conn.commit()
            return
        if proxy == "all":
            cur.execute('DELETE FROM proxies')
            conn.commit()
            return
        cur.execute('DELETE FROM proxies WHERE proxy = ?', (proxy, ))
        conn.commit()
    except Exception as e:
        logger.error(f"An error occurred delete proxy: {e}")
    finally:
        cur.close()

def get_proxy_list() -> list[dict[str, str]]:
    """
    get proxy list
    proxy = {
        "proxy": "proxy",
        "id": "id"
    }

    Returns:
        list[dict[str, str]]: proxy list
    """
    cur = conn.cursor()
    try:
        result = cur.execute('SELECT proxy, id FROM proxies').fetchall()
        proxy_list = []
        for proxy in result:
            proxy_list.append({"proxy": proxy[0], "id": proxy[1]})
        return proxy_list
    except Exception as e:
        logger.error(f"An error occurred get proxy list: {e}")
    finally:
        cur.close()

def get_accounts_count_by_proxy(proxy_id : int) -> int:
    """
    get accounts count by proxy

    Args:
        proxy_id (int): proxy id

    Returns:
        int: accounts count
    """
    sql = 'SELECT COUNT(id) FROM accounts WHERE proxy = ?'
    cur = conn.cursor()
    try:
        result = cur.execute(sql, (proxy_id, )).fetchone()
        return result[0]
    except Exception as e:
        logger.error(f"An error occurred get accounts count by proxy: {e}")
    finally:
        cur.close()

def get_admins_info() -> list[dict[str, int]]:
    """
    get admins info
    {
        "user_id": "user_id",
        "access_level": "access_level"
    }

    Returns:
        list[dict[str, int]]: admins
    """
    cur = conn.cursor()
    try:
        result = cur.execute('SELECT user_id, access_level FROM admins').fetchall()
        admins = []
        for admin in result:
            admins.append({"user_id": admin[0], "access_level": admin[1]})
        return admins
    except Exception as e:
        logger.error(f"An error occurred get admins info: {e}")
    finally:
        cur.close()

def delete_admin_from_db(user_id : int) -> None:
    """
    delete admin from database

    Args:
        user_id (int): user id
    """
    cur = conn.cursor()
    try:
        cur.execute('DELETE FROM admins WHERE user_id = ?', (user_id, ))
        conn.commit()
    except Exception as e:
        logger.error(f"An error occurred delete admin: {e}")
    finally:
        cur.close()

def get_accounts_statistics():
    cur = conn.cursor()
    try:
        result = cur.execute('SELECT phone_number, id FROM accounts').fetchall()
        accounts = []
        for account in result:
            accounts.append({"phone_number": account[0], "id": account[1]})
        return accounts
    except Exception as e:
        logger.error(f"An error occurred get accounts statistics: {e}")
    finally:
        cur.close()

async def delete_account(session_string : str):
    cur = conn.cursor()
    try:
        cur.execute('DELETE FROM accounts WHERE session_string = ?', (session_string, ))
        conn.commit()
    except Exception as e:
        logger.error(f"An error occurred delete account: {e}")
    finally:
        cur.close()

def get_accounts_count() -> int:
    """
    get accounts count

    Returns:
        int: accounts count
    """
    sql = 'SELECT COUNT(id) FROM accounts'
    cur = conn.cursor()
    try:
        result = cur.execute(sql).fetchone()
        return result[0]
    except Exception as e:
        logger.error(f"An error occurred get accounts count: {e}")
    finally:
        cur.close()