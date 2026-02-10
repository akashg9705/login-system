import database

def main():
    # 1. First, make sure the database is ready
    database.create_table()
    
    print("Welcome to the Simple Login System!")
    
    while True:
        print("\n--- Menu ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == '1':
            print("\n--- Registration ---")
            username = input("Choose a username: ")
            password = input("Choose a password: ")
            
            if username == "" or password == "":
                print("Error: Username and Password cannot be empty!", flush=True)
                continue
                
            success = database.add_user(username, password)
            
            if success:
                print("Registration successful! You can now login.", flush=True)
            else:
                print("Error: That username is already taken.", flush=True)
                
        elif choice == '2':
            print("\n--- Login ---")
            username = input("Username: ")
            password = input("Password: ")
            
            is_valid = database.check_user(username, password)
            
            if is_valid:
                print(f"Welcome back, {username}! You are logged in.", flush=True)
            else:
                print("Login failed: Incorrect username or password.", flush=True)
                
        elif choice == '3':
            print("Goodbye!", flush=True)
            break
        else:
            print("Invalid choice, please try again.", flush=True)

if __name__ == "__main__":
    main()
