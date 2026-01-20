def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a person"""
    profile = { }
    profile['first_name'] = first
    profile['last_name'] = last
    for i,j in user_info.items():
        profile[i] = j
        #profile[j] = i
    return profile
    
build_profile('Ahmad', 'Rufai', location='Kano,Nigeria', feild='Medicine')
user_info =  build_profile('Ahmad', 'Rufai', location='Kano,Nigeria', feild='Medicine')
print(user_info)    