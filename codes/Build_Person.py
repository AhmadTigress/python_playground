def build_person(first_name, last_name, age = ''):
    """Return a dictionary of information about a person"""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person
    
info = build_person('ibrahim', 'anis') 
info = build_person('ibrahim', 'anis', '83')
print(info)
info = build_person('ibrahim', 'anis', age = 57)
print(info)
info = build_person('ibrahim', 'anis', age = '78')
print(info)