import pygal
from random import randint

class Die():
	"""A class representing a single die."""
	
	def __init__(self, num_sides=6):
		"""Assume a six-sided sie."""
		self.num_sides = num_sides
		
	def roll(self):
		"""Return a random value between 1 and number of sides"""
		return randint(1, self.num_sides)
		
			
die = Die()

# Make some rolls, and store results in a list
results = []
for i in range(1000):
	result = die.roll()
	results.append(result)
	
# Analyze the results
frequencies = []
for value in range(1, die.num_sides+1):
	frequency = results.count(value)
	frequencies.append(frequency)	
	
print(frequencies)

# Visualize the results
hist = pygal.Bar()

hist.title = "Results of rolling one D6 1000 times."
hist.x_label = ['1', '2', '3', '4', '5', '6']
hist.x_title = "Results"
hist.y_title = "Frequency of Result"

hist.add('D6', frequencies)
hist.render_to_file('die_visual.svg')	