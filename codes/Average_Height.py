#Get height from user and split into a list of strings
height = input("Enter the list of height,separated with space: ")
height_list = height.split()
print(height_list)

#Convert list of strings to integers
for i in range(0,len(height_list)):
    height_list[i] = int(height_list[i])
print(height_list)

#Calculate length,sum and average
#Average = sum/length
sum = 0;
for i in height_list:
    sum = sum + i
print("The sum is :",sum)
length = len(height_list)
print("The length is :",length)

Average = sum/length
print("The average of the heights is :",Average)

