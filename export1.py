import psycopg2
import csv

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

# Query data from the table
cursor.execute("SELECT first_name, last_name, phone_number FROM contacts")
rows = cursor.fetchall()

# Export to CSV
with open("exported_contacts1.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["First Name", "Last Name", "Phone Number"])  # Header
    writer.writerows(rows)

cursor.close()
conn.close()
print("Data exported to 'exported_contacts1.csv'.")
