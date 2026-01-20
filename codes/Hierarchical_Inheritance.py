#Need to review this code again...
class Human:
    def __init__(self, name, age):
        print("calling init from Human class")
        self.name = name
        self.age = age
    def showDetails(self):
        print(f"My name is {self.name} and i am {self.age}years old.")
    def eat(self):
        print("I can eat")
        
class Male(Human):
    #def __init__(self, a_name, a_age):
        #Human.__init__(self, a_name, a_age)
    def sleep(self):
        print("I can sleep whole day.")
        
class Female(Human):
    def __init__(self, name, age, dance, program):
        print("calling init from Female class")
        #why do we need super in 'Female' class?
        #Chatgpt; explain each line of code
        super().__init__(name, age)
        self.dancer = dance
        self.programer = program
        
    def showDetails_F(self):
        Human.showDetails(self)  #what does this line do?
        print(f"I can dance: {self.dancer}")
    def work(self):
        print(f"I can code and run {self.programer}")
        
female = Female("Ahmad Rufai", 5, True, program)
female.work("android programs")
female.showDetails()
print(female.name)
print(female.age)
print(Male.mro())
print(Female.mro())
female.showDetails_F(True)