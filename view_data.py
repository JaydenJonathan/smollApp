import sqlite3

conn = sqlite3.connect("signins.db")
cur = conn.cursor()
cur.execute("SELECT * FROM signins")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()
