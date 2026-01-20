def print_models(unprinted_design, completed_models):
    """
    Simulate printing each device until none are left.
    Move each design to completed models after printing
    """
    #unprinted_design = ['iphone case', 'robot pendant', 'dodecahedron']
    #completed_models = []
    
    while unprinted_design:
        current_model = unprinted_design.pop()
        
        #Simulate creating a 3D print from the design
        print("\nPrinting model: " + current_model )
        completed_models.append(current_model)
        
        
def show_completed_models(completed_models):
    """To show all models that were printed"""
    print("\nThe following models have been printed: ")
    for i in completed_models:
        print(i)
        
unprinted_design = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_design[ : ], completed_models)
show_completed_models(completed_models)