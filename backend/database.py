
import psycopg2

def get_connection():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="Vehicle_analytics",
            user="postgres",
            password="root",
            port="5432"
        )

        return connection

    except Exception as e:
        print("Database Connection Error:", e)
        return None

# Save vehicle record
def save_vehicle(vehicle_id, vehicle_type, color, confidence):

    connection = get_connection()

    if connection is None:
        return False

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO vehicle_records
            (vehicle_id, vehicle_type, color, confidence)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (vehicle_id, vehicle_type, color, confidence)
        )

        connection.commit()

        cursor.close()
        connection.close()

        return True

    except Exception as e:
        print("Vehicle Save Error:", e)

        connection.rollback()
        connection.close()

        return False

# Get all vehicle records
def get_all_vehicles():

    connection = get_connection()

    if connection is None:
        return []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT * FROM vehicle_records
            ORDER BY detected_at DESC
        """)

        records = cursor.fetchall()

        cursor.close()
        connection.close()

        return records

    except Exception as e:
        print("Fetch Error:", e)
        connection.close()
        return []