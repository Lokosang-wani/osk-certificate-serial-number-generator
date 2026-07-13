from db import get_connection
connection = get_connection()

if connection is None:
    exit()

cursor = connection.cursor()

create_table_query = """
CREATE TABLE IF NOT EXISTS certificates (
 id SERIAL PRIMARY KEY,
 recipient_name TEXT NOT NULL,
 event_name TEXT NOT NULL,
 serial_number VARCHAR(10) UNIQUE NOT NULL,
 created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
 """

cursor.execute(create_table_query)

connection.commit()

cursor.close()
connection.close()

print("✅ Table created successfully!")