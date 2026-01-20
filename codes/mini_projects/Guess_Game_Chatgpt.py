import random

EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPTS = 5

def set_difficulty(level):
    if level == 'E':
        return EASY_LEVEL_ATTEMPTS
    else:
        return HARD_LEVEL_ATTEMPTS

def check_answer(guessed_number, answer):
    if guessed_number > answer:
        print("The guess is too high.")
        return False
    elif guessed_number < answer:
        print("The guess is too low.")
        return False
    else:
        print(f"You are right! The number is {answer}")
        return True
        
# The computer will choose a random number between and including 1 and 50. 
print("Let me think of a number between 1 and 50.")
answer = random.randint(1, 50)
# Uncomment below for debugging
# print(answer)

# Ask user to select level
print("Kindly select your level of difficulty...")
level = input("Enter 'E' for easy or 'H' for hard: ").upper()

# Set number of attempts based on difficulty
attempts = set_difficulty(level)

# Loop until either the player guesses correctly or runs out of attempts
while attempts > 0:
    print(f"You have {attempts} attempts remaining!")
    
    # Ask user to pick a number
    guessed_number = int(input("Guess a number: "))
    
    # Check the user's guess
    if check_answer(guessed_number, answer):
        break
    
    # Decrease attempts after every incorrect guess
    attempts -= 1

    # If no attempts left
    if attempts == 0:
        print("You've run out of attempts! Game over.")
        print(f"The correct number was {answer}.")
