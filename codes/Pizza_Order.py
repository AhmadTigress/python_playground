#Pizza Order program
#This code is not edficient beceause even if user enters wrong input for pepperoni...
#it will still proceed to the next line or code
  #Small pizza = 100
  #medium pizza = 200
  #large pizza = 300
  
#Pepperoni for small size = 30
#Pepperoni for medium and large pizza = 50

#Extra cheese for any size pizza = 20


print("Please, input your choice by typing S, M or L for Small, Medium or Large respectively.")
size = input("What size pizza do you want(S,M,L)?")
bill = 0;

if size in ["S","s"]:
    bill += 100
    print("Small size pizza is N100.")
    
elif size in ["M","m"]:
    bill += 200
    print("Medium pizza is N200.")
    
elif size in ["L","l"]:
    bill += 300
    print("Large pizza is N300.")
    
else:
    print("You have entered the wrong input!")
    exit()
    
  #P = add_pepperoni
P = input("Do you want pepperini? Y=Yes N=No...")
if P in ["Y","y"]:
    if size in ["S","s"]:
        bill += 30
        print(f"N{bill}")
    else:
        bill += 50
        print(f"N{bill}")
        
elif P in ["N","n"]:
    print("No pepperoni. Noted!")
    print(f"N{bill}")

else:
    print("You have entered wrong input!")
    exit()

  #E = Extra_cheese
E = input("Do you want extra cheese? Y=Yes N=No...")
if E in ["Y","y"]:
    bill += 20
    print(f"N{bill}")

elif E in ["N","n"]:
    print("No extra cheese. Noted!")
    print(f"N{bill}")
    
else:
    print("You have entered wrong input!")
    exit()
    
print(f"Your total bill is N{bill}.")
print("Thanks for your patronage. Enjoy your tasty pizza.")    