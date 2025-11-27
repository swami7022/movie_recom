import sqlite3

conn = sqlite3.connect(r"C:\Users\HP\movie\MovieDude\database\MovieDude.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(Users)")
print(cursor.fetchall())

conn.close()
