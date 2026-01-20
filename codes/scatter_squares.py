import matplotlib.pyplot as plt

x_values = list(range(1, 1001))
y_values = [x**2 for x in x_values]
#plt.scatter(x_values, y_values, c = (0.8,0.8,0.9), edgecolor = "none", s = 40)

#plt.cm.Blues: is a built-in sequential colormap in Matplotlib that goes from light blue to dark blue
plt.scatter(x_values, y_values, c = y_values, cmap = plt.cm.Reds, edgecolor = "none", s = 40)

#Set chart title and label axes
plt.title("Square Numbers", fontsize = 24)
plt.xlabel("Value", fontsize = 14)
plt.ylabel("Square of Value", fontsize = 14)

#Set size of thick labels.
plt.tick_params(axis = 'both', labelsize = 14)
plt.axis([0, 1100, 0, 1100000])

plt.savefig("scatter_squarespng.jpg")
plt.show()