import time
import psycopg2
import os

DB_HOST = os.getenv("POSTGRES_HOST", "postgres")
DB_PORT = 5432

while True:
    try:
        conn = psycopg2.connect(
    host=DB_HOST,
    port=DB_PORT,
    user="postgres",
    password="password",
    dbname="customer_db"
        )
        conn.close()
        print(" Database is ready!")
        break
    except psycopg2.OperationalError:
        print(" Waiting for database...")
        time.sleep(2)