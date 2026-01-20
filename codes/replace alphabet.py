"""
Write a program that asks the user word and prints the 
word with the lowercase letter 'a' replaced by the '@' symbol, 
and the lowercase letter 'o' replaced by a zero '0' and a space with '+'
Your program should work like this:
Enter a sentence: my favourite food is amala
my+f@v0urite+f00d+is+@m@l@
"""

sentence = input("Make a sentence with your favourite food: ").lower()
new_sentence = ""

for char in sentence:
    if char == 'a':
        new_sentence += '@'
    elif char == 'o':
        new_sentence += '0'
    elif char == ' ':
        new_sentence += '+'
    else:
        new_sentence += char
        
print(f"{sentence}\n{new_sentence}")        