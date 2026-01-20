"""
file.readline()
This method reads one line at a time from the file. 
You can repeatedly call file.readline() to read through the file line by line. 
It is useful when you want to handle large files without loading everything into memory at once.
"""
# Using readline() to read one line at a timeD
with open("ahmadrufai.txt", "r") as file:
    line = file.readline()
    while line:
        print(line.strip())  # strip() removes trailing newline characters
        line = file.readline()  # Move to the next line

"""
file.readlines()
This method reads all the lines in a file at once and returns them as a list. 
Each element in the list is a line from the file. 
It is useful if you want to work with all the lines at once 
but not suitable for very large files since it reads the entire file into memory.
"""
# Using readlines() to read all lines at once
with open("ahmadrufai.txt", "r") as file:
    lines = file.readlines()  # Reads all lines and returns a list

for line in lines:
    print(line.strip())  # Process each line from the list
