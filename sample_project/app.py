# app.py
# Simple user registration/login system (insecure by default)
import hashlib

users = {}

def register():
    print("=== Register ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Vulnerable: storing plaintext password
    users[username] = password
    print("User registered successfully!")

def login():
    print("=== Login ===")
    username = input("Enter username: ")
    password = input("Enter password: ")

    # Vulnerable: plain comparison, no hashing
    if username in users and users[username] == password:
        print("Login successful!")
    else:
        print("Login failed!")

def main():
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Choose option: ")
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
