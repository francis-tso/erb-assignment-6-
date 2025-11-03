import psycopg2
import json

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname="exercise",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)
cur = conn.cursor()

# Fetch 20 records
cur.execute("SELECT name, phone, sick_history, test_result FROM patients LIMIT 20")
rows = cur.fetchall()

# Convert to list of dictionaries
records = []
for row in rows:
    records.append({
        "name": row[0],
        "phone": row[1],
        "sick_history": row[2],
        "test_result": row[3]
    })

# Export to JSON string (or write to file)
json_output = json.dumps(records, indent=2)
print(json_output)

# Optional: write to file
with open("patients.json", "w") as f:
   f.write(json_output)

# Clean up
cur.close()
conn.close()
