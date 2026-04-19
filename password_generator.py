"""
Synent Technologies - Python Internship
Task 4: Password Generator (CLI)
Author: [Your Name]
Description: Generates secure random passwords with uppercase, lowercase,
             numbers, and special characters.
"""

import random
import string


def generate_password(length, use_upper, use_lower, use_digits, use_special):
    """Build a character pool based on user choices and generate a password."""

    character_pool = ""

    if use_upper:
        character_pool += string.ascii_uppercase   # A-Z
    if use_lower:
        character_pool += string.ascii_lowercase   # a-z
    if use_digits:
        character_pool += string.digits            # 0-9
    if use_special:
        character_pool += string.punctuation       # !@#$%^&*...

    # Make sure at least one character type was selected
    if not character_pool:
        print("❌ Error: You must select at least one character type!")
        return None

    # Randomly pick characters from the pool
    password = "".join(random.choice(character_pool) for _ in range(length))
    return password


def get_yes_no(prompt):
    """Ask a yes/no question and return True for yes, False for no."""
    while True:
        answer = input(prompt + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        else:
            print("   Please enter 'y' or 'n'.")


def get_password_length():
    """Ask the user for a valid password length."""
    while True:
        try:
            length = int(input("Enter password length (8-64): ").strip())
            if 8 <= length <= 64:
                return length
            else:
                print("   Length must be between 8 and 64.")
        except ValueError:
            print("   Please enter a valid number.")


def main():
    print("=" * 45)
    print("   🔐 Synent Password Generator")
    print("=" * 45)

    while True:
        print("\nConfigure your password:\n")

        length = get_password_length()
        use_upper   = get_yes_no("Include UPPERCASE letters? (A-Z)")
        use_lower   = get_yes_no("Include lowercase letters? (a-z)")
        use_digits  = get_yes_no("Include numbers?           (0-9)")
        use_special = get_yes_no("Include special characters? (!@#...)")

        password = generate_password(length, use_upper, use_lower, use_digits, use_special)

        if password:
            print("\n" + "-" * 45)
            print(f"✅ Your Password: {password}")
            print(f"   Length: {len(password)} characters")
            print("-" * 45)

        again = get_yes_no("\nGenerate another password?")
        if not again:
            print("\nGoodbye! Stay secure 🔒")
            break


if __name__ == "__main__":
    main()