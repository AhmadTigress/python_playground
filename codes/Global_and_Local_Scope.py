a = 10 #global scope
def display():
    a = 15 #local scope
    print(a)
    def show():
        print(a)
    show()
    
print("1st\n")    
display()
print("2nd\n")
print(a)

a,b = 5,6
if a<b:
    C = a + b  #In if block, C is not a local scope
print(C)    