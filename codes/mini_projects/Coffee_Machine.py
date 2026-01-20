import Coffee_Recipe as cp

profit = 0
#Available coffee recipe at the restaurant
resources = {
    "water":500,
    "milk": 200,
    "coffee": 100,        
}

#Check if there is enough available materials for the selected coffee
def check_resources(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
             print(f"Sorry there is not enough {item}")
             return False
    return True   #Only returns True if all resources are sufficient    
             
def process_coins():              
    print("Please insert coins.")
    total = 0
    coins_five = int(input("How many 5Rs coins? "))
    coins_ten = int(input("How many 10Rs coins? "))
    coins_twenty = int(input("How many 20Rs coins? "))
    total = coins_five*5 + coins_ten*10 + coins_twenty*20
    print(total)
    return total
    print(total)
    
def is_payment_successful(money_received, coffee_cost):
    if money_received >= coffee_cost:
        global profit
        profit += coffee_cost
        change = money_received - coffee_cost
        print(f"Here is your change; Rs{change}.")
        return True
    else:
        print("Sorry, that is not enough money. Money refunded.")
        return False
    
#let c_t represent coffee_type['ingredients']
def make_coffee(choice, c_t):
    for item in c_t:
        #why is "resources" used within this function without calling it?
        #Also, "resources" is a global scope
        resources[item] -= c_t[item]
    print(f"Here is your coffee; {choice}.")    
        
is_on = True
while is_on:
    #Ask user for their choice
    choice = input("What would you like have? (latte/espresso/cappaccino): ")
    
    #first option to switch off coffee machine
    if choice == 'off':
        is_on = False
        
    #Second option to make a report on the current resources and capital at disposal   
    elif choice == 'report':
        print(f"water = {resources['water']}ml")
        print(f"milk = {resources['milk']}ml")
        print(f"coffee = {resources['coffee']}kg")
        print(f"money = Rs{profit}")
        
    #Machine execute command according to choice from the user    
    else:
        if choice in cp.MENU:
            coffee_type = cp.MENU[choice]
            print(coffee_type)
            check_resources(coffee_type['ingredients'])
            if check_resources(coffee_type['ingredients']):
                #process_coins()
                payment = process_coins()   #the 'process_coins()' function returns a value for the variable 'payment'
                i_s_p = is_payment_successful(payment, coffee_type['cost'])
                if i_s_p:
                    make_coffee(choice, coffee_type['ingredients'])
        else:
            print("Sorry,your choice is currently no available.")
                    
            