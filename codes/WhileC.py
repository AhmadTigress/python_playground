count = 0
while True:
    print(count)
    count += 1
    if count == 500:
        break
    else:
        print("In else block")
print("Out from loop")