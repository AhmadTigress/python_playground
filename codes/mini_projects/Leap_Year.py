"""Know if your birth year was leap year"""

birth_year = int(input("Which year were born? "))

if birth_year % 4 == 0:
    if birth_year % 100 == 0:
        if birth_year % 400 == 0:
            print("Yes, it is a leap year")
        else:
            print("No, it is not a leap year.")
    else:
        print("It is a leap year.")
else:
    print("Not leap year.")
    
"""    
if yr % 4 == 0:
    print("leap year")
elif yr % 100 == 0:
    print("Not leap year")
elif yr % 400 == 0:
    print("Leap year")
"""    