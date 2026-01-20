import json

user= input("what is your name?")
filename = "username.json"
with open(filename, "w") as file:
    json.dump(user,file)
    print(f"We will remember you when you {user} when come back")