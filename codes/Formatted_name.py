def get_formatted_name(first_name, last_name):
    """Return a full name neatly formated"""
    full_name = first_name + " " + last_name
    return full_name.title()
    
get_formatted_name('david', 'rufai')
name = get_formatted_name('david', 'rufai')
print(name)


def get_formatted_name(first_name, middle_name, last_name):
    """Return a full name neatly formated"""
    full_name = first_name + " " + middle_name + " " + last_name
    return full_name.title()
    
name1 = get_formatted_name('abubakr', 'nuhu', 'adinoyi')
print(name1)


#To make an argument optional
def get_formatted_name(first_name, last_name, middle_name = ''):
    """Return a full name neatly formated"""
    full_name = first_name + " " + middle_name + " " + last_name
    return full_name.title()
    
get_formatted_name('aliyu', 'ridwan', 'boladale')
name2 = get_formatted_name('aliyu', 'ridwan', 'Boladale')
print(name2)

def get_formatted_name(first_name, last_name, middle_name = ''):
    """Return a full name neatly formated"""
    if middle_name:
        full_name = first_name + " " + middle_name + " " + last_name
    else:
        full_name = first_name + " " + last_name
        
    return full_name.title()
get_formatted_name('david', 'rufai', 'eneye')
name3 = get_formatted_name('david', 'rufai', 'eneye')
name4 = get_formatted_name('david', 'rufai')
print(name3)
print(name4)