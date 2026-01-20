def is_prime(number):
    """To check if a number is a prime number"""
    #To rule out 1
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True        
    
#Input from the user
try:
    num = int(input("Enter a number to check if it is a prime: "))
    if is_prime(num):
        print(f{num, is a prime number.})
    else:
        print(num + "is not a prime number.")
        
except ValueError:
    print("Please, enter a valid integer.")
    
    