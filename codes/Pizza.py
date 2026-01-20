def make_pizza(*toppings):
    """
    Print the list of toppings that have been requested.
    Summarize the pizza we are about to make.
    """
    print("\nMaking pizza with the following toppings: ")
    for topping in toppings:
        print(topping)
    
make_pizza('pepperoni')    
make_pizza('mushroom', 'green pepper', 'extra cheese')