import psycopg2
import csv

# Database connection parameters
db_config = {
    'host': 'localhost',
    'port': 5432,
    'dbname': 'exercise',
    'user': 'postgres',
    'password': '123'
}

# Connect to PostgreSQL
conn = psycopg2.connect(**db_config)
cursor = conn.cursor()

# Replace 'your_table_name' with the actual table name
cursor.execute("SELECT * FROM books LIMIT 20")
rows = cursor.fetchall()

# Get column names
column_names = [desc[0] for desc in cursor.description]

# Write to CSV file
with open('output.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(column_names)  # Write header
    writer.writerows(rows)         # Write data rows

# Close connection
cursor.close()
conn.close()
