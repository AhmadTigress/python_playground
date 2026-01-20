"""
Write a Python program that prints numbers from 1 to 100. 
However, for multiples of 3, print 'Fizz' instead of the 
number, for multiples of 4, print 'Buzz', and for numbers 
that are multiples of both 3 and 4, print 'FizzBuzz'. 
For all other numbers, simply print the number itself.
"""
for i in range(1,101):
    if i%3 == 0:
        print("Fizz")
    elif i%4 == 0:
        print("Buzz")
    elif i%3 == 0 and i%4 == 0:
        print("FizzBuzz")
    else:
        print(i)