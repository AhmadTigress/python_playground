import csv
#from matplotlib import pyplot as plt 

# Get highs from file
filename = "weather.csv"
with open(filename) as file:
	reader = csv.reader(file)
	header_row = next(reader)
	print(header_row)
	
	# To display header details and its index
	for index, column_header in enumerate(header_row):
		print(index, column_header)
		
	highs = []
	for row in reader:
		high = row[9]
		highs.append(high) 
		#print(highs)
	print(highs)	
"""

# Plot data
fig = plt.figure(dpi=128, figsize=(10, 6))
plt.plot(highs, c='red')	
						
# Format plot.
plt.title("Daily high temperature, June 2016", fontsize=24)
plt.xlabel(' ', fontsize=16)
plt.ylabel("Temperature (F)", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=16)

								
plt.show()														"""										