
#A function that encrypt messages
def encryption(plain_text, shift_key):
    """This function encrypt messages sent"""
    cipher_text = ' '  #INTERNET
    for i in plain_text:
        if i in alpha_letters:
            position = alpha_letters.index(i)
            new_position = (position + shift_key) % 26
            cipher_text = cipher_text + alpha_letters[new_position]
            
            #cipher_text.join((alpha_letters[new_position]))
        else:
            cipher_text = cipher_text + i
    print(cipher_text)        
    
def decryption(cipher_text, shift_key):
    """To decrypt encoded message"""
    plain_text = ' '
    for i in cipher_text:
        if i in alpha_letters:
            position = alpha_letters.index(i)
            new_position = (position - shift_key) % 26
            plain_text = plain_text + alpha_letters[new_position]
        else:
            plain_text = plain_text + i
    print(plain_text)   
    
alpha_letters = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
end = False
while not end:
    option = input("Type 'E' for encryption and 'D' for decryption:\n").upper()
    shift_key = int(input("Enter your shift key:\n"))
    #Accept message to be encrypted
    if option == 'E':
        plain_text = input("Type your message:\n").upper()
        encryption(plain_text, shift_key)
    elif option == 'D':
        cipher_text = input("Type your message:\n").upper()
        decryption(cipher_text, shift_key)
    else:
        print("You have entered a wrong option! Pls, enter again:...")
    #cipher_text = input("Type your message:\n").upper()
    #Choice of encryption pattern
    #shift_key = int(input("Enter your shift key:\n"))
            
    #if option == 'E':
        #encryption(plain_text, shift_key)
    #elif option == 'D':
        #decryption(cipher_text, shift_key)
    #else:
        #print("You have entered a wrong option! Pls, enter again:...")
        
    play_again = input("Type 'yes' to continue or 'no' to exit.\n").lower()
    if play_again == 'no':
        print("Have a nice day!")
        end = True