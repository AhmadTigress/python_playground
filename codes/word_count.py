def count_words(filename):
    """Count the approximate number of words in any text file"""
    #filename = "sample3.txt"
    
    try:
        with open(filename) as file:
            contents = file.read()
        
    except FileNotFoundError:
        print(f"This file; {filename} does not exist.File is missing!")
        
    else:
        #Count the approximate number of words in the file
        words = contents.split()
        num_words = len(words)
        print(f"The file {filename} has about {num_words} words.")
        
        
#filename = "sample3.txt"
#count_words(filename)        
        
filenames = ["sample3.txt", "ahmadrufai.txt", "good.txt", "jump.txt"]
for filename in filenames:
    count_words(filename)