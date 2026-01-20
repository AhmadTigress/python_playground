x = 63  #global variable
def display():
    a = 20  #local variable
    
    def show():
        global a
        a = a + 1
        print(a)
    print(f"The value of a before function call is {a}")    
    show()
    print(f"The value of a after function call is {a}")

print(f"Value before the display function is {a}")
display()
print(f"value outside the display funcion is {a}")