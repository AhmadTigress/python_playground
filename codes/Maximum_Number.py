num = input("Enter list of numbers: ")
num_list = num.split()
print(num_list)

#1st method: To convert from strings to integer
#num_list = [int(n) for n in num_list]

#2nd method:
for n in range(0,len(num_list)):
    num_lista = [int(n) for n in num_list]
    
A = print(len(num_list))
B = len(num_list)

count = 0
for n in num_list:
    count = count + 1
    #num_list[n] = int(num_list[n])
#print(f"The length of the list is {count}")

print("The length is: ", B)
print(f"The length is {B}")

#for i in count:
    #num_list[n] = int(num_list[n])
print(max(num_list))