def add(a, b):
    """To find the sum of two variables"""
    if a == 0 & b == 0:
        return "You have entered zero for both variables!"
    else:
        return a + b
        
var1 = int(input("Enter your first variable: \n"))
var2 = int(input("Enter your second variable: \n"))
result = add(var1, var2)
print(result)