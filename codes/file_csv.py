"""
A CSV file is a plain text file that stores data in a tabular format, 
where each line represents a row and each value in the row is separated by a comma (,). 
It is commonly used for exporting and importing data between different applications 
like Excel, databases, or web services.
"""


import csv

# Writing to a CSV file
with open("example.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "Country"])
    writer.writerow(["Alice", 30, "USA"])
    writer.writerow(["Bob", 25, "UK"])

# Reading from a CSV file
with open("example.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
        
"""
A JSON file is a lightweight, text-based data format used to represent structured data as JavaScript objects. 
It is often used for exchanging data between a server and a web client (browser) in web applications, 
but it is language-agnostic, meaning it can be used with any programming language.
"""

import json

# Writing to a JSON file
data = {
    "name": "Alice",
    "age": 30,
    "country": "USA",
    "languages": ["English", "Spanish"]
}

with open("example.json", "w") as file:
    json.dump(data, file)

# Reading from a JSON file
with open("example.json", "r") as file:
    data = json.load(file)
    print(data)
