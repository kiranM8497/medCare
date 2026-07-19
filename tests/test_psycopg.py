import psycopg

HOST = "localhost"
PORT = 5433
DB = "medcare"
USER = "medcare"
PASSWORD = "medcare123"

print(f"Connecting to {HOST}:{PORT}/{DB} as {USER}")

conn = psycopg.connect(
    host=HOST,
    port=PORT,
    dbname=DB,
    user=USER,
    password=PASSWORD,
)

print("✅ Connected!")
conn.close()