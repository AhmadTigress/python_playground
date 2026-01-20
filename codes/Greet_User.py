def greet_user(usernames):
    """Send greetings to a list of users"""
    for user in users:
        msg = "Hello " + user.title() + "! How are you doing today?"
        print(msg)
        
users = ['ahmad rufai', 'nuhu', 'ilyas']
greet_user(users)