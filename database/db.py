import sqlite3
import os
print(os.path.abspath("ngo.db"))
conn = sqlite3.connect("ngo.db")
cursor = conn.cursor()

# Students Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT
)
""")

# Volunteers Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS volunteers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    hours INTEGER
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS donations(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donor_name TEXT,
    amount REAL,
    date TEXT
)
""")


conn.commit()
conn.close()

print("Tables Created Successfully!")