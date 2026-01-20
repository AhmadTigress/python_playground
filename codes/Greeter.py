def get_formatted_name(first_name, last_name):
    """Return a full name neatly formated"""
    full_name = first_name + " " + last_name
    return full_name.title()
    
#This is an infinite loop
while True:
    
    #Get names from users
    print("\nPlease, tell me your name")
    print("(Enter 'q' at anytime to quit.)")
    
    f_name = input("Enter your first name: ")
    if f_name == 'q':
        break;
        
    l_name = input("Enter your last name: ")      
    if l_name == 'q':
        break;
    
    get_formatted_name(f_name, l_name)
    formatted_name = get_formatted_name(f_name, l_name)
    print("\nHello! " + formatted_name)    
        