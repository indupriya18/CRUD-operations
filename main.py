import psycopg

conn = psycopg.connect(
    host="localhost",
    dbname="studentdb",
    user="postgres",
    password="Indu@1234"
)

cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER
)
""")

conn.commit()

print("Table created!")

cur.close()

cur = conn.cursor()

cur.execute(
    "INSERT INTO students (name, age) VALUES (%s, %s)",
    ("Indu", 22)
)

conn.commit()

print("Data inserted!")

cur.close()
cur = conn.cursor()

cur.execute("SELECT * FROM students")

rows = cur.fetchall()

for row in rows:
    print(row)

cur.close()
conn.close()