import random
import string

while True:

    print("\n==============================")
    print("   RANDOM PASSWORD GENERATOR")
    print("==============================")

    length = int(input("Enter password length: "))

    print("\nChoose Password Options:")
    print("1. Letters")
    print("2. Letters + Numbers")
    print("3. Letters + Numbers + Symbols")

    choice = int(input("Enter your choice (1-3): "))

    if length < 1:
        print("Password length must be positive!")
        continue

    if choice == 1:
        characters = string.ascii_letters
    elif choice == 2:
        characters = string.ascii_letters + string.digits
    elif choice == 3:
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        print("Invalid choice!")
        continue

    password = ''.join(random.choice(characters) for i in range(length))

    print("\nGenerated Password:", password)

    again = input("\nGenerate another password? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you for using Password Generator!")
        break