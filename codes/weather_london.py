
import csv
from matplotlib import pyplot as plt
from datetime import datetime

first_date = datetime.strptime("20270101", "%Y%m%d")
print(first_date)

file_path ="/drive/My Drive/Data Science/london_weather.csv"

#filename = "weather.csv"
with open(file_path) as file:
        reader = csv.reader(file)
        header_row = next(reader)
        print(header_row)
        
        
        for index, column_header in enumerate(header_row):
            print(index, column_header)
            
            
        highs, lows, dates = [], [], []
        for row in reader:
            high = int(float(row[4]))
            highs.append(high)
            
            low = int(float(row[6]))
            lows.append(low)

            date = datetime.strptime(row[0], "%Y%m%d")
            dates.append(date)

            if len(highs) == 50:
                  break                                     
                                                            
        print(highs)
        print(lows)
        print(dates)

    
# Plot data.
fig = plt.figure(dpi=128, figsize=(10, 6))
plt.plot(highs, c='red')

# Format plot.
plt.title("Daily high temperature, Jan 2016", fontsize=24)
plt.xlabel('', fontsize=16)
plt.ylabel("Temperature (F)", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=16)

plt.show()