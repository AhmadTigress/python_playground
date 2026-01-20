class Instructor:
    def __init__(self, instructor_name, address):
        self.n = instructor_name
        self.a = address
        self.followers = 0
    
instructor_1 = Instructor("Jenny", "Gurgaon")  
print(type(instructor_1))

#No need to write much lines of codes
#instructor_1.name = "Payal"
#instructor_1.address = "Delhi"
print(instructor_1.n)
print(instructor_1.a)


instructor_2 = Instructor("Payal", "Delhi")
#No need to write plenty lines of code
#instructor_2.name = "Jenny"
#instructor_2.address = "Delhi"
print(instructor_2.n)
print(instructor_2.a)