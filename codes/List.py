number = [10,1,10,-67]

number.sort()
print(number)


number.reverse()
print(number)

print(max(number))
print(min(number))

number.append(43)
print(number)

number.insert(2,46)
print(number)

number.extend([45,8,97])
print(number)

number[3] = -7
print(number)

number[1:4] = [1,2,3]
print(number)