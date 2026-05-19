import psycopg

# Connect to PostgreSQL
conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname="studentdb",
    user="postgres",
    password="Indu@1234"
)

print("Connected successfully!")

# Close connection
conn.close()