import secrets
import string
from db import get_connection

# Available characters: A-Z and 0-9
CHARACTERS = string.ascii_uppercase + string.digits


def generate_serial():
    """
    Generate a random certificate serial number.
    Example: OSK-A8X9P2
    """
    serial = "".join(secrets.choice(CHARACTERS) for _ in range(6))
    return f"OSK-{serial}"


def generate_unique_serial():
    """
    Generate a serial number that does not already exist
    in the certificates table.
    """
    connection = get_connection()
    cursor = connection.cursor()

    while True:
        serial = generate_serial()

        query = """
        SELECT serial_number
        FROM certificates
        WHERE serial_number = %s;
        """

        cursor.execute(query, (serial,))
        result = cursor.fetchone()

        # If no matching serial was found, it's unique
        if result is None:
            cursor.close()
            connection.close()
            return serial


# Test the generator
if __name__ == "__main__":
    print(generate_unique_serial())