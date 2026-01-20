class Instructor:
    followers = 0
    def __init__(self, name, address):
        self.N = name
        self.A = address
        #self.followers = 0
        
    def display(self, subject_name):
        print("Hi")
        print(f"Hello everyone, i am {self.N} from {self.A}.")
        print(f"I teach {subject_name} course")
        
    def update_followers(self, follower_name):
        self.followers += 1
        
    def new(self, abc, efd):
        self.mood = abc
        self.react = efd
        print(f"The girl is {self.mood}.Her boyfriend broke her heart")
        print(f"she will be {self.react} because she trusted him")
        pass
        
instructor_1 = Instructor("Ahmad", "Nigeria")

print(instructor_1.N)
print(instructor_1.display("Python"))
instructor_1.update_followers
print(instructor_1.followers)
print("\n")

#without returnig None; we remove the print()
instructor_1.display("Python and C++")
instructor_1.new("unhappy and depressed", "very angry")
instructor_2 = Instructor("Jiya", "Gurgaon")
instructor_2.update_followers("David")
print(instructor_2.followers)
instructor_2.update_followers("David")
print(instructor_2.followers)
instructor_2.update_followers("David")
print(instructor_2.followers)
