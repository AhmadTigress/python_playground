list1 = ["hi","hello","welcome"]
names = ["krishn","Ram","Madhav"]
for item in list1:
    for name in names:
        print(item,name)
        if item == "hello" and name == "Ram":
            break     # or continue
    print("Out from inner loop")
print("Out from outer loop")