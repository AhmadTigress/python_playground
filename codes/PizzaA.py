def make_pizza(size, *toppings):
    """
    Print the list of toppings that have been requested.
    Summarize the pizza we are about to make.
    """
    print("\nMaking a " + str(size) + "inch size pizza with the following toppings: ")
    for topping in toppings:
        print(topping)
    
make_pizza(17, 'pepperoni')    
make_pizza(6, 'mushroom', 'green pepper', 'extra cheese')