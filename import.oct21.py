import psycopg2
import csv

# Database connection details
conn = psycopg2.connect(
    dbname="exercise",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Create table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    phone VARCHAR(20),
    sick_history VARCHAR(100),
    test_result VARCHAR(20)
)
""")

# Path to your CSV file
csv_file_path = "sampledata.oct21.csv"

# Read and insert CSV data
with open(csv_file_path, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        cur.execute("""
            INSERT INTO patients (name, phone, sick_history, test_result)
            VALUES (%s, %s, %s, %s)
        """, (row['Patient Name'], row['Phone'], row['Sick History'], row['Test Result']))

# Commit and close
conn.commit()
cur.close()
conn.close()
print("CSV data imported successfully.")
