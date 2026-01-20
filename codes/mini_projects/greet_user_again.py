import json

def get_stored_username():
    """Greet the user by name"""
    
    #Load username if it has been stored previously
    #Otherwise, prompt for the username and store it
    filename = "username.json"
    
    try:
        with open(filename) as file:
            user = json.load(file)
            
    except FileNotFoundError:
        return None
        
    else:        
        return user
        
        
def greet_user():
    """Greet the user by name"""
    user = get_stored_username()
    if user:
        print(f"Welcome back, {user}!")
    else:
        user = input("What is your name? ")
        filename = "username.json"
        with open(filename, "w") as file:
            json.dump(user, file)
            print(f"We will remember you when you comeback, {user}.")
            
        
greet_user()       