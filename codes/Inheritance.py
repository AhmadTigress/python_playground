class Human:
    def __init__(self, num_heart):
        self.num_eyes = 2
        self.num_nose = 1
        self.heartbeat = num_heart
    
    def eat(self):
        print(f"I can eat")
    def work(self, cook):
        print("I can work.")
        print(f"I am a good at {cook}")
        
        
class Male(Human):
    def __init__(self, name, quest):
        super().__init__("Tachycardia")
        self.N = name
        self.P = quest
        
    def flirt(self):
        print("I can flirt.")
    def work(self):
        super().work("Frying")
        print("I can code")
    def display(self):
        print(f"Hello, my name is {male_1.N} and i love {male_1.P}")
        
male_1 = Male("Daniel", "Swimming")
(male_1.eat())
(male_1.work())
print(male_1.num_eyes)
print(male_1.N)
print(male_1.P)
print(f"The patient is currently with {male_1.heartbeat}")
male_1.display()