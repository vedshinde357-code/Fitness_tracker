import sqlite3

conn = sqlite3.connect("database.db")

conn.execute("DROP TABLE IF EXISTS activity")

conn.execute("""
CREATE TABLE activity(
id INTEGER PRIMARY KEY AUTOINCREMENT,
activity TEXT,
weight INTEGER,
calories INTEGER,
user_email TEXT
)
""")

conn.commit()
conn.close()

print("Activity table fixed")