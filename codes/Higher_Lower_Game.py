import random

import Game_Logo
import Game_Data

print(Game_Logo.logo)
score = 0

def accountinfo(account):
    """A funtion to display the values stored in the choosen dictionary"""
    name = account["name"]
    description = account["description"]
    follower = account["follower_count"]
    country = account["country"]
    return f"{name}, a {description} from {country}."


def check_answer(follower_1, follower_2, guess):
    if follower_1 < follower_2:
        if guess == 1:
            return False
        else:
            return True
    else:
        if guess == 1:
            return True
        else:
            return False
            
account_2 = random.choice(Game_Data.data)            
is_correct = True
while is_correct:
    
    #Select any dictionary from database
    account_1 = account_2
    account_2 = random.choice(Game_Data.data)
    while account_1 == account_2:
        account_2 = random.choice(Game_Data.data)
    print(account_1)
    print(account_2)
    print("\n")
    
    accountinfo(account_1)
    accountinfo(account_2)
    print(f"Compare 1: {accountinfo(account_1)}")
    print("\nVS\n")
    print(f"Compare 2: {accountinfo(account_2)}")
    
    #Accept input from users
    guess = int(input("Who has more follower? Type 1 or 2: "))
    follower_1 = account_1["follower_count"]
    follower_2 = account_2["follower_count"]
    print(follower_1)
    print(follower_2)
    
    is_correct = check_answer(follower_1, follower_2, guess)
    if is_correct:
        score += 1
        print(f"You are right. Your score is {score}.")
    else:
        print(f"You are wrong. Your score is {score}.")
        break