import random

# List of possible words
word_list = ["apple", "beautiful", "potato", "kingdom", "medicine"]
# Randomly choose a word from the list
word = random.choice(word_list)
print(word)

# Represent the chosen word as underscores
#Creates a list of underscores of the same length as the chosen word, 
#representing the hidden word.
display = ['_' for i in range(len(word))]
print(display)
#Prints the initial state of the word with underscores separated by spaces.
#Convert the list to a string and add a space between underscores
spaced = ' '.join(display)
print(spaced)

# Set the number of attempts
attempts = 6

# Set to keep track of guessed letters
letters_guessed = set()

# Get user's name
name = ""
while not name.isalpha():
    name = input("Welcome to Hangman game! \nEnter your preferred game name: ").capitalize()
    if not name.isalpha():
        print("Please, enter your name using letters only;")

# Validate the user's name
print(f"Hi {name}, glad to have you here! \nYou will be playing against the computer today.\nThe computer has randomly chosen a word.")
print("You will try to guess what word it is.")

# Allow the user to guess a letter or the full word
game = True
while game and attempts > 0:
    print(f"You have {attempts} attempts left")
    guess = input("Guess a letter in the word or enter the full word: ").lower()

    # User inputs a letter
    if len(guess) == 1:
        if not guess.isalpha():
            print("Please enter a valid letter.")
        elif guess in letters_guessed:
            print("You have already guessed that letter. Try again!")
            attempts -= 1
        elif guess not in word:
            print("Sorry, that letter is not part of the word.")
            letters_guessed.add(guess)
            attempts -= 1
        else:
            print("Great! That letter is in the word.")
            # Update the display with the guessed letter
            for i, letter in enumerate(word):
                if letter == guess and display[i] == '_':
                    display[i] = guess
                    break;

    # User inputs the full word
    elif len(guess) == len(word):
        if guess == word:
            print("Great job! You guessed the word correctly.")
            break
        else:
            print("Sorry, that was not the word we are looking for.")
            attempts -= 1

    # Invalid input length
    else:
        print("The length of your guess is not the same as the correct word.")
        attempts -= 1

    print("Current word: " + ' '.join(display))
    print("Letters guessed: " + ', '.join(letters_guessed))

    # Check for win condition
    if '_' not in display:
        print(f"Congratulations {name}, you have guessed the word: {word}")
        break

# Game over message
if attempts == 0 and '_' in display:
    print(f"Game over! The word was: {word}")
