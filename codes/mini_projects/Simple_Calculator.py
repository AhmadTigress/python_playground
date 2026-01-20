def add(a,b):
    """find the addition of two numbers"""
    return a + b
    
def subtract(a,b):
    """Subtrac two numbers"""
    return a - b
    
def multiply(a,b):
    """Multiplication of two numbers"""
    return a * b
    
def divide(a,b):
    """Find the division of given values"""
    if b == 0:
        print("Error: You cannot divide by zero")
        return None
    else:
        return a / b
    
operations_dict = {
    "+":add,
    "-":subtract,
    "*":multiply,
    "/":divide    
}

def calculator():
    number1 = float(input("Enter your first number: "))
    print("You can work with any of these operators:")
    for symbol in operations_dict:
        print(symbol)
        
    continue_flag = True
    while continue_flag:
        op_symbol = input("Pick an operation: ")
        
        #only accept operators within the dictionary
        if op_symbol not in operations_dict:
            print("You have entered an invalid operator. Please, choose from +,-,/,*. only")
            continue;
            
        number2 = float(input("Enter the next number: "))
        calculator_function = operations_dict[op_symbol]  #subtract
        output = calculator_function(number1, number2)
        print(f"{number1} {op_symbol} {number2} = {output}")
        
        #Ask if user would like to continue or exit
        should_continue = input(f"Enter 'Y' to continue calculation with {output} \nEnter 'x' to exit \nEnter 'n' to start a new calculation\n").lower()
        if should_continue == 'y':
            number1 = output #previous value becomes our initial value
        elif should_continue == 'n':
            #To begin a new call from a fresh point
            continue_flag = False
            calculator()
        else:
            continue_flag = False
            print("Bye!")
            break;
            
#Start the calculator            
calculator()        