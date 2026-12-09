
import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json"
DATABASE = "books.db"

def fetch_books():

    print("Connecting to Open Library API...")

    try:
        response = requests.get(
            API_URL,
            params={"q": "python", "limit": 20},
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        books = data.get("docs", [])

        print("Books fetched successfully!")
        print("Total books received:", len(books))

        return books

    except requests.exceptions.RequestException as error:
        print("API connection error:", error)
        return []

def create_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT,
            publication_year INTEGER
        )
    """)

    connection.commit()
    connection.close()

    print("Database and table created successfully!")

def store_books(books):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    inserted_count = 0

    for book in books:

        book_id = book.get("key")
        title = book.get("title", "Unknown Title")

        authors = book.get("author_name", [])
        author = ", ".join(authors) if authors else "Unknown Author"

        year = book.get("first_publish_year")

        if not book_id:
            continue

        cursor.execute("""
            INSERT OR IGNORE INTO books
            (book_id, title, author, publication_year)
            VALUES (?, ?, ?, ?)
        """, (book_id, title, author, year))

        inserted_count += cursor.rowcount

    connection.commit()
    connection.close()

    print("New books inserted:", inserted_count)

def display_books():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT title, author, publication_year
        FROM books
        ORDER BY title
        LIMIT 20
    """)

    records = cursor.fetchall()

    print("\n========== STORED BOOKS ==========")

    for book in records:

        print("\nTitle:", book[0])
        print("Author:", book[1])
        print("Publication Year:", book[2])

    print("\nTotal books stored:", len(records))

    connection.close()

def main():

    create_database()

    books = fetch_books()

    if books:
        store_books(books)
        display_books()
    else:
        print("No books available to store.")


if __name__ == "__main__":
    main()
