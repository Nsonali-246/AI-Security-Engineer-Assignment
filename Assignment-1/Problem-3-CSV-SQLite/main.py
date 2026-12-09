
import csv
import sqlite3

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    city TEXT
)
""")

with open("users.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for user in reader:
        cursor.execute("""
        INSERT INTO users (name, email, city)
        VALUES (?, ?, ?)
        """, (
            user["name"],
            user["email"],
            user["city"]
        ))

connection.commit()

cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("USER INFORMATION")
print("----------------")

for record in records:
    print(record)

print("\nTotal users:", len(records))

connection.close()
