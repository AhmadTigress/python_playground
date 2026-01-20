weight = float(input("Enter your weight in kg:"))
height = float(input("Enter your height in meters."))

bmi = round(weight/height**2)

if bmi < 16.5:
    print(f"Your BMI is {bmi}.You are severly underweight.")

if bmi < 18.5:
    print(f"Your BMI is {bmi}.You are underweight.")

elif bmi < 24.9:
    print(f"Your BMI is {bmi}.You have a normal weight.")

elif bmi < 29.9:
    print(f"You BMI is {bmi}.You are overweight.")

elif bmi < 34.9:
    print(f"Your BMI is {bmi}.You are obese.")
    
else :
    print(f"Your BMI is {bmi}.You are extremely obese.")
        