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
            try:
                high = int(float(row[4]))
                low = int(float(row[6]))
                date = datetime.strptime(row[0], "%Y%m%d")
            except ValueError:
                print(f"{date}, file missing")
            else:
                highs.append(high)
                lows.append(low)
                dates.append(date)
             

        print(highs)
        print(lows)
        print(dates)


# Plot data.
fig = plt.figure(dpi=128, figsize=(10, 6))
plt.plot(dates, highs, c='red', alpha=0.44)
plt.plot(dates, lows, c='green', alpha=0.66)
plt.fill_between(dates, lows, highs, facecolor='blue', alpha=0.27)

#
# Format plot.
plt.title("Daily high and low temperature, Jan 1979", fontsize=24)
plt.xlabel('', fontsize=16)
fig.autofmt_xlabel()
plt.ylabel("Temperature (F)", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=16)

plt.show()