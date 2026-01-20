import random
EASY_LEVEL_ATTEMPTS = 10
HARD_LEVEL_ATTEMPTS = 5

def set_difficulty(level):
    if level == 'E':
        return EASY_LEVEL_ATTEMPTS
    else:
        return HARD_LEVEL_ATTEMPTS
        
def check_answer(guessed_number, answer):
    if guessed_number > 50:
        print("The guess is above the range. Pls, check your input and try again!")
        return False
    elif guessed_number < 1:
        print("The guess is below the range. Pls, check your input and try again!")
        return False
    elif guessed_number > answer:
        print("Your guess is too high.")
        return False
    elif guessed_number < answer:
        print("Your guess is too low.")
        return False
    else:
        print(f"You are right! The number is {answer}")
        return True
        
        
#The computer will choose a random number between and including 1 and 50. 
print("Let me think of a number 1 to 50.")
random.randint(1,50)
answer = random.randint(1,50)
#print(answer)

#Ask user to select level
print("Kindly select your level of difficulty...")
level = input("Enter 'E' for easy or 'H' for hard: ").upper()
#attempt 5 or 10, select easy or hard
attempts = set_difficulty(level)


while attempts > 0:
    print(f"You have {attempts} attempts remaining!")
    
    #Ask user to pick a number
    guessed_number = int(input("Guess a number: "))
    if check_answer(guessed_number, answer):
        break;
        
    #Decrease attempt after every incorrect guess
    attempts -= 1
    
    if attempts == 0:
        print("You have run out of attempts. GAME OVER!")
        print(f"The correct answer was {answer}.")