"""
nested if statements refer to placing one if statement 
inside another if statement. It allows more complex decision-making 
conditions.
"""
height = int(input("What is your height in fts?: "))

if height >= 3:
    print("You can ride")
    age = int(input("Pls, kindly enter your age: "))
    if age <= 18:
        print("Your ticket cost $250.")
    else:
        print("Your ticket cost $500.")

else:
    print("You are not allowed to ride.")
    
print("Bye")