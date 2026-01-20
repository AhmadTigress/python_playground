import random

names = input("Enter everybody's name separated by comma: ").upper()
names_list = names.split(",")
print(names_list)
L = len(names_list)

#select a random person
A = random.randint(0,L-1)
chosen = names_list[A]
print(chosen)
print(f"{chosen} will pay the bill.He is very Rich")