import sqlite3

conn1 = sqlite3.connect('db.db')
cur1 = conn1.cursor()
sql = "SELECT * FROM proxys"
cur1.execute(sql)
result = cur1.fetchall()

conn2 = sqlite3.connect('database.db')
cur2 = conn2.cursor()
for row in result:
    sql = "INSERT INTO proxies (proxy) VALUES (?)"
    values = (row[1],)
    cur2.execute(sql, values)
    conn2.commit()

conn1.close()
conn2.close()
print("done")