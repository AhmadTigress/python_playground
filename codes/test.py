def city_country(city_name, country_name):
    """To display the name of a city with its country and display a message."""
    formatted_name = '"' + city_name.title() + ", " + country_name.title() + '"'
    print(formatted_name)
    return formatted_name

while True:
    # To take user cities and countries from users
    n_city = input("Choose a city: ")
    n_country = input("Enter your country: ")
    
    choice = city_country(n_city, n_country)
    print(choice)
    break

def city_pairs(cityA, cityB, cityC):
    """To return a dictionary of cities associated with their countries."""
    countries = {'United Kingdom': cityA, 'Germany': cityB, 'France': cityC}
    return countries
    
best = city_pairs('London', 'Berlin', 'Paris') 
print(best)
