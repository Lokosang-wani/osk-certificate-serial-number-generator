from db import get_connection
from generator import generate_unique_serial


def create_certificate():
    recipient = input("\nRecipient Name: ").strip()
    event = input("Event Name: ").strip()

    serial = generate_unique_serial()

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO certificates
    (recipient_name, event_name, serial_number)

    VALUES (%s, %s, %s);
    """

    cursor.execute(query, (recipient, event, serial))

    connection.commit()

    cursor.close()
    connection.close()

    print("\n==============================")
    print("Certificate Created Successfully!")
    print("==============================")
    print(f"Recipient : {recipient}")
    print(f"Event     : {event}")
    print(f"Serial    : {serial}")


def view_certificates():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT *
    FROM certificates
    ORDER BY id;
    """

    cursor.execute(query)

    certificates = cursor.fetchall()

    if len(certificates) == 0:
        print("\nNo certificates found.")
    else:
        print("\n========== Certificates ==========")

        for certificate in certificates:
            print(f"\nID        : {certificate[0]}")
            print(f"Recipient : {certificate[1]}")
            print(f"Event     : {certificate[2]}")
            print(f"Serial    : {certificate[3]}")
            print(f"Created   : {certificate[4]}")

    cursor.close()
    connection.close()


def search_certificate():
    serial = input("\nEnter Serial Number: ").upper()

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT *
    FROM certificates
    WHERE serial_number = %s;
    """

    cursor.execute(query, (serial,))

    certificate = cursor.fetchone()

    if certificate is None:
        print("\nCertificate not found.")
    else:
        print("\n========== Certificate Found ==========")
        print(f"ID        : {certificate[0]}")
        print(f"Recipient : {certificate[1]}")
        print(f"Event     : {certificate[2]}")
        print(f"Serial    : {certificate[3]}")
        print(f"Created   : {certificate[4]}")

    cursor.close()
    connection.close()


def delete_certificate():
    serial = input("\nEnter Serial Number: ").upper()

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    DELETE FROM certificates
    WHERE serial_number = %s;
    """

    cursor.execute(query, (serial,))

    connection.commit()

    if cursor.rowcount == 0:
        print("\nCertificate not found.")
    else:
        print("\nCertificate deleted successfully.")

    cursor.close()
    connection.close()


def show_statistics():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
    SELECT COUNT(*)
    FROM certificates;
    """

    cursor.execute(query)

    total = cursor.fetchone()[0]

    print("\n========== Statistics ==========")
    print(f"Total Certificates: {total}")

    cursor.close()
    connection.close()


def main():

    while True:

        print("\n===================================")
        print(" OSK Certificate Serial Generator")
        print("===================================")
        print("1. Create Certificate")
        print("2. View Certificates")
        print("3. Search Certificate")
        print("4. Delete Certificate")
        print("5. Statistics")
        print("6. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            create_certificate()

        elif choice == "2":
            view_certificates()

        elif choice == "3":
            search_certificate()

        elif choice == "4":
            delete_certificate()

        elif choice == "5":
            show_statistics()

        elif choice == "6":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid option. Please try again.")


if __name__ == "__main__":
    main()