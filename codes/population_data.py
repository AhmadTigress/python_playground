import json

# Load the data into a list
filename = "new.json"
with open(filename) as file:
    population_data = json.load(file)
    
# Print  the 2022 population for each country 
for population_dictionary in population data:
    if population_dictionary["pop2022"]:
        country_name = population_dictionary["country"]
        population = population_dictionary["pop2022"]
        print(f"{country_name}: {population}")
        
        
        
import json

# Load the data into a list
filename = "/content/drive/My Drive/Data Science/new.json"
with open(filename) as file:
    population_data = json.load(file)

# Sort the data by the country name
sorted_population_data = sorted(population_data, key=lambda x: x["country"])

# Print the 2022 population for each country in alphabetical order
for population_dictionary in sorted_population_data:
    if population_dictionary["pop2022"]:
        country_name = population_dictionary["country"]
        population = population_dictionary["pop2022"]
        print(f"{country_name}: {population}")
