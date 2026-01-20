def make_shirt(shirt_size, shirt_class):
    """This displays the size of the shirt and the class it belongs"""
    print("The size of this shirt is " + shirt_size)
    print("This size " + shirt_size + " belongs the class of " + shirt_class.title())
    return shirt_class.title()
    
print(make_shirt('4', 'mbbs/bds 2018'))   



def make_shirt(small_size, medium_size, large_size, shirt_class= 'the students of BUK'):
    """This displays the size of the shirt and the class it belongs"""
    print("The size of this shirt are: " + small_size + " " + medium_size + " " + large_size)
    print("This size " + large_size + " belongs to " + shirt_class.title())
    return shirt_class.title()
    
print(make_shirt('4', '7', '17'))   


