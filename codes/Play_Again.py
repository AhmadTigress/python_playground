import random

import Game_Logo
import Game_Data

print(Game_Logo.logo)

def accountinfo(account):
    """A function to display the values stored in the chosen dictionary"""
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description} from {country}."

def parse_follower_count(follower_count):
    """Converts follower count string (e.g., '7M+' or '473K+') into an integer."""
    if 'M' in follower_count:
        return int(float(follower_count.replace('M', '').replace('+', '')) * 1_000_000)
    elif 'K' in follower_count:
        return int(float(follower_count.replace('K', '').replace('+', '')) * 1_000)
    elif follower_count.isdigit():
        return int(follower_count)
    return 0  # For cases where there's no follower count or invalid format

def check_answer(follower_1, follower_2, guess):
    """Checks the user's guess."""
    if follower_1 < follower_2:
        return guess == 2
    else:
        return guess == 1

def play_game():
    score = 0
    account_2 = random.choice(Game_Data.data)            
    is_correct = True

    while is_correct:
        # Select any dictionary from the database
        account_1 = account_2
        account_2 = random.choice(Game_Data.data)

        # Ensure the two accounts are not the same
        while account_1 == account_2:
            account_2 = random.choice(Game_Data.data)

        # Display account information
        print(f"Compare 1: {accountinfo(account_1)}")
        print("\nVS\n")
        print(f"Compare 2: {accountinfo(account_2)}")

        # Accept input from users with validation
        guess = input("Who has more followers? Type 1 or 2: ")
        while guess not in ['1', '2']:
            guess = input("Invalid input. Please type 1 or 2: ")

        # Convert follower counts to integers for comparison
        follower_1 = parse_follower_count(account_1["follower_count"])
        follower_2 = parse_follower_count(account_2["follower_count"])

        # Check if the user's guess is correct
        is_correct = check_answer(follower_1, follower_2, int(guess))
        if is_correct:
            score += 1
            print(f"You are right! Your score is {score}.")
        else:
            print(f"You are wrong. Your final score is {score}.")
            correct_answer = 1 if follower_1 > follower_2 else 2
            print(f"The correct answer was {correct_answer}. {accountinfo(account_1) if correct_answer == 1 else accountinfo(account_2)} has more followers.")
            break

    # Ask if the user wants to play again
    play_again = input("Do you want to play again? Type 'yes' or 'no': ").lower()
    if play_again == 'yes':
        play_game()
    else:
        print("Thank you for playing!")

# Start the game
play_game()
