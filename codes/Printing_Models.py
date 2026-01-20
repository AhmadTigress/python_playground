#Start with some designs that need to be printed
unprinted_design = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []

#Simulate printing each design, untill none are left.
#Move each design to completed_models after printing
while unprinted_design:
    current_printing = unprinted_design.pop()
    
    #Simulate creatung a 3D print from the design
    print("printing model: " + current_printing)
    completed_models.append(current_printing)
    
#Display all completed models
print("\nThe following models have been printed: ")
for completed_model in completed_models:
    print(completed_model)