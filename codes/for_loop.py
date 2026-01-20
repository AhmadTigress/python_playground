"""
what is a 'for' loop?
A for loop in programming is used to repeat a block of code 
a certain number of times or to iterate over items in a 
collection (like a list, tuple, string, etc.). 
"""
name = ['Isaac','Ahmad','Mustapha']
for i in name:
    print(i)
    if i == 'Ahmad':
        print("Hey! It's me your friend.")
        
print("\n") 

number = [2,3,4,5,6,7]
for i in number:
    square = i**2
    five = i**5
    print(square) # It gives result for each and every digit in the list
    print(five)
    
print("\nWithout indentation...")    
print(five) # Withouth indentation, it gives result for only the last digit in the list
print(square) # Same...