import json
import psycopg2

# Load JSON data from a file
with open('sample-data-oct20.json', 'r') as file:
    books = json.load(file)

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="exercise",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Create table (if not exists)
cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id SERIAL PRIMARY KEY,
        book_name TEXT,
        author TEXT,
        year INT,
        price NUMERIC
    )
""")

# Insert data
for book in books:
    cur.execute("""
        INSERT INTO books (book_name, author, year, price)
        VALUES (%s, %s, %s, %s)
    """, (book['bookName'], book['author'], book['year'], book['price']))

# Commit and close
conn.commit()
cur.close()
conn.close()
