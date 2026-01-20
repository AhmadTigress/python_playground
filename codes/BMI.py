name = input("Pls, kindly enter your 'First name' and 'Surname':")
reg = input("Enter your Registration number:")
w = input("what is your weight? Pls, enter.....")
h = input("what is your height? Pls, enter.....")

#print("Hello! Dear " + name + ", Your reg no_ is " + reg + ". Your height is " + h + " and your weight is " + w + ". Your Body Mass index(BMI) is " + str(bmi) )

wt = int(w)
ht = float(h)

bmi = wt/(ht*ht)
RD = (round(bmi,2))

print("\nHello! Dear " + name.title() + ", Your reg no_ is " + reg + ". \nYour height is " + h + " and your weight is " + w + ". \nYour Body Mass index(BMI) is " + str(RD) )