import secrets
import string

characters = string.ascii_uppercase + string.digits

def generate_serial():
    serial = ""

    for _ in range(6):
        serial += secrets.choice(characters)

    return f"OSK-{serial}"


if __name__ == "__main__":
    print(generate_serial())


