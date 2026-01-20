class Circle:
    pi = 3.14   #Class Object  Attribute
    def __init__(self,radius):
        self.radius = radius
        self.area = Circle.pi * radius * radius
        
    def get_circumference(self,g):
        return 2 * Circle.pi * self.radius 
        
circle_1 = Circle(4)
print(circle_1.get_circumference(6))

circle_2 = Circle(14)
A = circle_2.get_circumference(36)
print(A)

B = circle_1.area
print(B)
C = circle_2.area
print(C)
print(f"The circumference of circle 1 is {circle_1.get_circumference(6)}")
print(f"The circumference of circle 2 is {circle_2.get_circumference(6)}")
print(f"Area of the circle 1 is {circle_1.area}")
