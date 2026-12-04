
from database import get_connection

conn = get_connection()

if conn:
    print("PostgreSQL Connected Successfully!")
    conn.close()
else:
    print("Database Connection Failed!")