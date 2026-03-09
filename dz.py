import sqlite3

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL
)
""")

books = [
    ("1984", "George Orwell"),
    ("The Hobbit", "J.R.R. Tolkien"),
    ("Fahrenheit 451", "Ray Bradbury")
]

cursor.executemany("INSERT INTO books (title, author) VALUES (?, ?)", books)
conn.commit()

cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)

book_id = int(input())
cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
conn.commit()

cursor.execute("SELECT * FROM books")
for book in cursor.fetchall():
    print(book)

conn.close()
