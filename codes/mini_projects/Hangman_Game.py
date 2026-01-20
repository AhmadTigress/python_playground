import random

#List of possible words
word_list = ["apple","beautiful","potato","kingdom","medicine"]
alphabets = ['abcdefghijklmnopqrstuvwxyz']
#Randomly choose a word from the list
word = random.choice(word_list)
print(word)

#Create an empty list
#display = [chosen_word]
#print(chosen_word)

#Represent the chosen word as underscore
display = " "
for i in range(0,len(word)):
    display = display + '-'
print(display)

#convert to string and add space between each character
spaced = ' '.join(display)

##??????? why converting to list?
abc = list(display)
#set the number of attempts
attempts = 6

#set to keep track of guessed letters
letters_guessed = set()

#Get users name
name = input(" Welcome to Hangman game! \n Enter your preferred game name: ").capitalize()

#Use a decision making process to accept only alphabet as name
if name.isalpha() == True:
    print("Hi",name.title(),", glad, to have you here! \nYou will be playing against the computer today.\nThe computer will randomly choose a word")
    print("You will try to guess what word it is.")
    print("You can always invite your friends for a fun time together.")
    print("Good luck! Have fun playing.")
    
else:
    print("Please,enter your name using letters only.")
    name = input("Enter a game name here: ")
    print("Hi",name.title(),"please go through the rules of the game below.")
    
#Allow user to guess a leter and compare the letter to a choosen word
game = True
while game and attempts > 0:
    print(f"You have {attempts} attempts")
    guess = input("Guess a letter in the word or enter the full word.").lower()
    
    #User input a letter
    if len(guess) == 1:
        if guess not in alphabets:
            print("You are yet to enter a letter.Check your entry and make sure you enter an alphabet not a number.")
        elif guess in letters_guessed:
            print("You have already guessed that letter before.Try again!")
        elif guess not in word:
            print("Sorry,that letter is not part of the word")
            letters_guessed.append(guess)
            attempts -= 1
        elif guess in word:
            print("Great! that letter exist in the word.")
            letters_guessed.append(guess)
        else:
            print("Check your entry! You might have entered the wrong entry.")
    
    #User input full word
    elif len(guess) == len(word):
        if guess == word:
            print("Great job! You guessed the word correctly")
            guessed = True
            
        else:
            print("Sorry,that was not the word we are looking for.")
            attempts -= 1
    
    #User input letters but not equal to the total number of letters in the word to guess
    else:
        print("The length of your guess is not the same as the correct word.")
        attempts -= 1
    
    
    print("Your guessed letter is ",guess)
    for i in range(len(word)):
        letter =word[i]
        #print(letter)
        
        if letter == guess:
            display[i] == guess
            #print(display)
    
    status = ''
    for letter in word:
        if letter in letters_guessed:
            status += letter
        else:
            status += '_'
    print(status)