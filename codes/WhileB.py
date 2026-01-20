count = 5
while count > 0:
    print(count)
    count -= 1
    
    if count == 3:
        print("Break encountered")
        break
    else:
        print("In else block")
print("Loop completed")