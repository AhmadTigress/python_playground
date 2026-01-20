item_dict = {"Rice": 200, "Beans": 300, "Bread":400, "Rice and Beans": 500*(1-0.1), "Rice and Bread": 600*(1-0.1), "Beans and Bread": 700*(1-0.1), "All 3": 200+300+400*(1-0.25)}
price = 0

for index,key in enumerate(item_dict.items(), start=1):
    print(f"\n{index}. {key}  ")
    if index == 3:
        break
        
print("We have a combo pack for two choices and a mega combo for all three(3)")   

print("")
choice = input("\nMake your choice by entering (1 or 2 or 3):")

if choice not in ["1","2","3"]:
    print("You made a wrong choice")
elif choice == "1":
    price += item_dict["Rice"]
elif choice == "2":
    price += item_dict["Beans"]
    
    
    
    
print(price)    
    