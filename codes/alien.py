alien_0 = {'color': 'green', 'point': 5}
print(alien_0)    

alien_0['x_position'] = 0
alien_0['y_position'] = 25
print(alien_0)

print("\nThe color is " + alien_0['color'] + ".")

alien_0['color'] = 'yellow'
print("\nThe color is now " + alien_0['color'] + ".")

alien_0['speed'] = 'medium'
print(alien_0)
#alien_0['speed'] = 'fast'
print("Original x_position: " + str(alien_0['x_position']) + ".")

#Move alien to the right.
#Determine how far to move the alien based on the current speed.
if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    #This must be a fast alien
    x_increment = 3
    
#The new position is the old position plus the increment
alien_0["x_position"] = alien_0["x_position"] + x_increment

print("New x_position: " + str(alien_0['x_position']))
#alien_0['speed'] = 'fast'
#alien_0["x_position"] = alien_0["x_pos(ition"] + x_increment
print("New x_position: " + str(alien_0['x_position']))

#delete a key-value in a dictionary
del alien_0['point']
print(alien_0)

#keys(), values(), items()
print("\nThese are the keys,values and items.")
print("1...." + str(alien_0.keys()))
print("2...." + str(alien_0.values()))
print("3...." + str(alien_0.items()))