"""
Have you heard of the "rock-paper-scissors" game?

Rock paper scissors is a hand game, usually played 
between two people, in which each player simultaneously 
forms one of three shapes with an outstretched hand. 
"""


import random

user_choice = input("Enter your choice: Type R for Rock,P for papper and S for Scissors.").upper()
computer_choice = random.choice(["R","P","S"])
print(f"{computer_choice} is the computers choice")
# R S P >> R>S>P 0 1 2---

if computer_choice == user_choice:
    print("It's a draw")
    
elif user_choice == 'R' and computer_choice == 'S':
    print("You win")
    
elif user_choice == 'S' and computer_choice == 'P':
    print("You win")
    
elif user_choice == 'P' and computer_choice == 'R':
    print("You win")
    
else:
    print("You lose")