count = 1
while count <= 10:
    print(count)
    count += 1
    if count == 7:
        print("Hello man")
        print("I will break now")
        break
    print("Hi")
print("Out from loop")