def show_magician(magicians):
    """To display the names of all magicians"""
    for magician in magicians:
        print(magician.upper() + ", you are an amazing magician")
    print("Thank you all for coming.")  
    return magicians
    
magicians = ['Ahmad', 'Rabiu', 'Lawrence', 'Peter', 'Barakah']  
show_magician(magicians[ : ])