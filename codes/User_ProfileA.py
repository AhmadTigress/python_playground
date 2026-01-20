def user_profile(first, last, **details):
    """To print out my firstname,lastname and other details about me"""
    info = { }
    info['Firstname'] = first
    info['Lastname'] = last
    
    #To recieve and print out as much input
    for i,j in details.items():
        info[i] = j
    return info    
        
user_profile('abubakar', 'nuhu', level='400L', satus='single', personality='kind')
details = user_profile('abubakar', 'nuhu', level='400L', satus='single', personality='kind')
print(details)