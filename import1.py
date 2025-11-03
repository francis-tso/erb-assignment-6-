import csv
import psycopg2
import re

# Database connection settings
DB_HOST = "localhost"
DB_NAME = "clinic"
DB_USER = "postgres"
DB_PASS = "123"

# Connect to PostgreSQL
conn = psycopg2.connect(
    host=DB_HOST,
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASS
)
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS contacts (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    phone_number VARCHAR(8)
)
""")
conn.commit()

# Validate phone number: must be exactly 8 digits
def is_valid_phone(phone):
    return re.fullmatch(r"\d{8}", phone) is not None

# Read and import CSV
with open("sample-data1.csv", newline="") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        first = row["First Name"]
        last = row["Last Name"]
        phone = row["Phone Number"]
        if is_valid_phone(phone):
            cursor.execute("""
                INSERT INTO contacts (first_name, last_name, phone_number)
                VALUES (%s, %s, %s)
            """, (first, last, phone))

conn.commit()
cursor.close()
conn.close()
print("Import complete.")
