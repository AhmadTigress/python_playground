def city_country(city_name, country_name):
    """To display the name of a city with it country and display a message"""
    formatted_name = print('"' + city_name.title() + ", " + country_name.title() +'"')
    print(formatted_name)
    return formatted_name
    
while True:
    #To take user cities and countries from users
    n_city = input("choose a city: ")
    n_country = input("Enter your country: ")
    
    choice = city_country(n_city, n_country)
    print(choice)
    break
    
def city_pairs(cityA, cityB, cityC):
    """To display a dictionary of a cities with it country and display a message"""
    countries = {'united kingdom': cityA, 'germany': cityB, 'france': cityC }
    return countries
    
best = city_pairs('london', 'berlin', 'paris') 
print(best)