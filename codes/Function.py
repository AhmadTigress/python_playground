def describe_pet(animal_type, pet_name):
    """Display information about a pet,"""
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name + ".")
    
describe_pet('hamster', 'harry')    
describe_pet('dog','willie')
describe_pet(animal_type = 'cow', pet_name = 'orubebe')


def describe_pet(animal_type, pet_name = 'Ahmad Rufai'):
    """Display information about a pet,"""
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type + "'s name is " + pet_name + ".")
describe_pet('lion')    