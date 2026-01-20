student_data = [
        {
         "Name": "Ram",
         "roll_no": 10,
         "age": 20,
         "course": "python"
         },
         {
         "Name": "Mohan", 
         "roll_no": 20, 
         "age": 22, 
         "course": "java"
         },    
]

def new_student(name, roll_no, age, course):
    """To add a dictionry of one or more students to a list of dictionaries"""
    #Allocating keys and values to the empty dictionary
    student = { }
    student["Name"] = name
    student["roll_no"] = roll_no
    student["age"] = age
    student["course"] = course
    
    student_data.append(student)
    
#new_student("Ahmad Rufai", 14, 24, "Python")   
name = input("what is your name?")
roll_no = int(input("What is your roll number?"))
age = int(input("what is your age?"))
course = input("what is your programming language?")

print(student_data)