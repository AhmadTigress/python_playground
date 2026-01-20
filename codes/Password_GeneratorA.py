import random 

small_letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
alpha_letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers = ['0','l','2','3','4','5','6','7','8','9']
symbols = ['!','@','#','$','%','^','&','*','(',')','_','+']

#Get instruction from the users
print("Hello! Welcome to passwors generator...")
n_letters = int(input("How many letters do you want in your password? \n"))
n_symbols = int(input("How many symbols? \n"))
n_numbers = int(input("How many numbers? \n"))

#Generate random letters based on users input
password = ""
for i in range(0, n_letters):
    a = random.choice(small_letters + alpha_letters)
    password = password + a
#print(password)

#Generate random symbols based on users input
for i in range(0, n_symbols):
    b = random.choice(symbols)
    password = password + b
#print(password)

#Generate random numbers based on users input
for i in range(0, n_numbers):
    c = random.choice(numbers)
    password = password + c
#print(password)

#Convert password from string to list
password_list = list(password)

#Shuffle the combined characters to randomize the password
random.shuffle(password_list)


#Convert the list to a string
password_shuffled = ''.join(password_list)

#Display the final password
print(password_shuffled)