#date = {
#    key1 : {dictionary1},
#    key2 : {dictionary2},
#    key3 : {key1 : {dictionaryA}, key2 : {dictionaryB}, key3 : value}    
#    key4 : [list1]        
#}

student_data = {
    "Ram": {"roll_no": 10, "age": 20, "course": "python"},
    "Mohan": {"roll_no": 20, "age": 22, "course": "java"},    
}
print("1.")
print(student_data)
print("2.")
print(student_data["Mohan"])
print("3.")
print(student_data["Mohan"]["roll_no"])
print("4.")
student_data["Mohan"]["Phone_no"]=+2349031334427
print("5.")
print(student_data)
print("6.")
del student_data["Mohan"]["age"]
print("7.")
print(student_data)
print("8.")
student_data["Mohan"].pop("course")
print("9.")
#print(student_data["Mohan"].pop("course"))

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
print(student_data[0])
print(student_data[1]["course"])