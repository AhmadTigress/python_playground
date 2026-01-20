def describe_city(city, country = 'ghana'):
    """List of countries and their capitals"""
    print("\nI love " + city.title() + ".")
    print(city.title() + " is the capital of " + country.upper())
    return city.title()
    
describe_city('berlin', 'germany')
describe_city('paris', 'france')
describe_city('accra')
describe_city('abuja', 'nigeria')
