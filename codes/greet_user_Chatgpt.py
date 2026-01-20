import json

def get_stored_usernames():
    """Load the stored usernames if available."""
    filename = "usernames.json"
    try:
        with open(filename) as file:
            users = json.load(file)
    except FileNotFoundError:
        return []
    else:
        return users

def store_usernames(users):
    """Store the list of usernames."""
    filename = "usernames.json"
    with open(filename, "w") as file:
        json.dump(users, file)

def greet_user():
    """Greet the user by name or ask if they are new."""
    users = get_stored_usernames()
    
    if users:
        new_user = input("Are you a new user? (yes/no): ").lower()
        
        if new_user == 'no':
            # Display the list of previous users
            print("Here are the stored users:")
            for index, user in enumerate(users, 1):
                print(f"{index}. {user}")
                
            # Ask the user to select their username
            try:
                selection = int(input("Select your number from the list: "))
                if 1 <= selection <= len(users):
                    print(f"Welcome back, {users[selection - 1]}!")
                else:
                    print("Invalid selection.")
            except ValueError:
                print("Please enter a valid number.")
        else:
            add_new_user(users)
    else:
        print("No previous users found.")
        add_new_user(users)

def add_new_user(users):
    """Prompt the new user for their name and store it."""
    username = input("What is your name? ")
    users.append(username)
    store_usernames(users)
    print(f"We will remember you when you come back, {username}.")

# Run the greeting function
greet_user()
