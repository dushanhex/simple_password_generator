import random
import string

def generate_password(length=12):
    # define character sets
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # Combine all characters
    all_chars = letters + digits + symbols

    # Generate password
    password = ''.join(random.choice(all_chars) for _ in range(length))

    return password

# Main Program
print("=== PASSWORD GENERATOR ===")
length = int(input("Enter password length (default 12):") or 12)

password = generate_password(length)
print(f"\nYour password: {password}")
