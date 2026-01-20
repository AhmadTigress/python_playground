"""
What is a tuple?
In Python, a tuple is an immutable (unchangeable) and 
ordered collection of items. Like lists, tuples can 
hold elements of any data type, including other tuples. 
However, once a tuple is created, you cannot modify its 
contents (add, remove, or change items).
"""
tuple1 = (12,6,-8,"jeeny",True)
print(tuple1[2])

tuple2 =(45,) #without comma, its int data type
print(type(tuple2))
print(len(tuple1))

tuple4 = (45,67,90)
tuple5 = (tuple1,tuple4)
print(tuple5)
#print(tuple5[3])

tuple6 = tuple1 + tuple4
print(tuple6)

print(len(tuple5))
print(len(tuple6))

