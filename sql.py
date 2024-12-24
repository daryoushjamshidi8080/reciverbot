import sqlite3

conn1 = sqlite3.connect('database.db')
cur1 = conn1.cursor()

sql = "ALTER TABLE admins ADD COLUMN access_level INTEGER DEFAULT 1"
cur1.execute(sql)

conn1.commit()
conn1.close()
