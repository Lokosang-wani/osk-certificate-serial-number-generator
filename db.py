import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

try:
    # Connect to PostgreSQL
    connection = psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

    print("✅ Connected to PostgreSQL successfully!")

    # Close the connection
    connection.close()

except Exception as e:
    print("❌ Connection failed!")
    print(e)