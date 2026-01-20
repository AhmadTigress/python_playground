import time
import random

# Helper function to simulate typing effect
def print_typing(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# Player class to handle attributes and actions
class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.stress = 0
        self.energy = 100
        self.money = 100
        self.knowledge = 0
        self.social_life = 50
        self.day = 1
        self.week = 1
    
    def status(self):
        print(f"\n--- {self.name}'s Status ---")
        print(f"Health: {self.health}")
        print(f"Stress: {self.stress}")
        print(f"Energy: {self.energy}")
        print(f"Money: ${self.money}")
        print(f"Knowledge: {self.knowledge}")
        print(f"Social Life: {self.social_life}")
        print(f"Day: {self.day} | Week: {self.week}\n")
    
    def rest(self):
        self.energy = min(100, self.energy + 30)
        self.stress = max(0, self.stress - 10)
        print_typing("You took some rest. Energy and stress levels have been adjusted.")
    
    def study(self):
        if self.energy >= 20:
            self.knowledge += 10
            self.energy -= 20
            self.stress += 5
            print_typing("You studied hard. Your knowledge has increased.")
        else:
            print_typing("You are too tired to study. Consider resting.")
    
    def work(self):
        if self.energy >= 30:
            self.money += 20
            self.energy -= 30
            self.stress += 10
            print_typing("You worked a part-time job. You earned some money.")
        else:
            print_typing("You are too tired to work. Consider resting.")
    
    def socialize(self):
        if self.energy >= 15:
            self.social_life += 10
            self.energy -= 15
            self.stress -= 5
            print_typing("You hung out with friends. Your social life improved and stress reduced.")
        else:
            print_typing("You are too tired to socialize. Consider resting.")
    
    def pass_day(self):
        # Update player status at the end of the day
        self.day += 1
        if self.day > 7:
            self.day = 1
            self.week += 1
            print_typing(f"--- End of Week {self.week - 1} ---")
            self.weekly_review()
        
        self.energy = max(0, self.energy - 10)
        self.health = max(0, self.health - random.randint(0, 5))
        self.stress = min(100, self.stress + random.randint(0, 10))
        print_typing(f"Day {self.day} has ended. Your status has been updated.")
        self.status()
    
    def weekly_review(self):
        # Review player's progress at the end of each week
        print_typing(f"--- Week {self.week} Review ---")
        if self.knowledge >= 50 * self.week:
            print_typing("You're on track academically.")
        else:
            print_typing("You need to study more to keep up with the coursework.")
        
        if self.stress > 75:
            print_typing("You're highly stressed. Consider managing your time better to reduce stress.")
        if self.health < 50:
            print_typing("Your health is deteriorating. Make sure to take care of yourself.")
        if self.money < 50:
            print_typing("Your finances are low. Consider working a part-time job to earn more money.")
        if self.social_life < 30:
            print_typing("Your social life is suffering. Consider spending more time with friends.")

        # Check for game-ending conditions
        if self.health <= 0 or self.stress >= 100:
            print_typing("You have reached a critical state. Unfortunately, you have to drop out of medical school.")
            print_typing("GAME OVER")
            exit()

        if self.week > 4:
            print_typing("Congratulations! You have successfully completed the 4-week challenge and graduated from medical school!")
            print_typing("Your final status:")
            self.status()
            print_typing("THE END")
            exit()

# Main game loop
def game_loop(player):
    while True:
        print_typing(f"\n--- Day {player.day}, Week {player.week} ---")
        player.status()
        print_typing("What would you like to do today?")
        print("1. Study")
        print("2. Rest")
        print("3. Work part-time job")
        print("4. Socialize")
        print("5. End the day")
        
        choice = input("Enter your choice (1-5): ")
        if choice == '1':
            player.study()
        elif choice == '2':
            player.rest()
        elif choice == '3':
            player.work()
        elif choice == '4':
            player.socialize()
        elif choice == '5':
            player.pass_day()
        else:
            print_typing("Invalid choice. Please select a valid option.")

# Introduction to the game
def start_game():
    print_typing("Welcome to 'Med School: Survival RPG'!\n")
    name = input("Enter your character's name: ")
    player = Player(name)
    print_typing(f"\nHello, {player.name}! You are now a medical student starting your first week.")
    print_typing("Your goal is to survive and thrive in medical school over the next 4 weeks.")
    print_typing("You will need to balance your studies, health, social life, and finances to succeed.\n")
    player.status()
    game_loop(player)

# Run the game
if __name__ == "__main__":
    start_game()
