#Open file for writing, create if it doesn't exist('w' mode)
with open("ahmadrufai.txt", "w") as file:
    file.write("Hello, my name is Ahmad Rufai.\n")
    file.write("Today, i am creating a file or overwriting a file.\n")
    
#Open file for appending('a' mode)
with open("ahmadrufai.txt", "a") as file:
    file.write("A new line has just been added.\n")
    
#Open file for reading('r' mode)
with open("ahmadrufai.txt", "r") as file:
    content = file.read()
    print(content)


#Alternatively, use file.readline() to read one line at a time 
#or file.readlines() to get a list of all lines.
#Read line by line
with open("ahmadrufai.txt", "r") as file:
    for line in file:
        print(line.strip())