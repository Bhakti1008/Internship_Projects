import hashlib
import getpass
import re

# Store users 
users = {}


# Function to hash password

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Function to check password strength

def is_strong_password(password):
    if (len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[!@#$%^&*]", password)):
        return True
    return False

# Register User
def register():
    username = input("Enter username: ")
    
    if username in users:
        print("Username already exists!")
        return
    
    password = getpass.getpass("Enter strong password: ")
    
    if not is_strong_password(password):
        print("Password must contain:")
        print("   - At least 8 characters")
        print("   - One uppercase letter")
        print("   - One lowercase letter")
        print("   - One digit")
        print("   - One special character (!@#$%^&*)")
        return
    
    users[username] = hash_password(password)
    print("Registration successful!")


# Login User

def login():
    username = input("Enter username: ")
    
    if username not in users:
        print("User not found!")
        return
    
    attempts = 3
    
    while attempts > 0:
        password = getpass.getpass("Enter password: ")
        
        if users[username] == hash_password(password):
            print("✅ Login successful!")
            return
        else:
            attempts -= 1
            print(f"Incorrect password! Attempts left: {attempts}")
    
    print("Account locked due to too many failed attempts.")


# Main Menu

while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")
    
    choice = input("Choose option: ")
    
    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")