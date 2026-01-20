class Bird:
    def speak(self):
        print("Chirp Chirp")

class Cat:
    def speak(self):
        print("Meow Meow")

# Example of polymorphism: same method `speak` behaves differently based on the object
animals = [Bird(), Cat()]
for animal in animals:
    animal.speak()  # Output: Chirp Chirp and Meow Meow
