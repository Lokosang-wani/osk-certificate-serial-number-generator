import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    try:
        connection = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT")
        )
        return connection

    except Exception as e:
        print("❌ Connection failed!")
        print(e)
        return None


# Test the connection only when this file is run directly
if __name__ == "__main__":
    conn = get_connection()

    if conn:
        print("✅ Connected to PostgreSQL successfully!")
        conn.close()