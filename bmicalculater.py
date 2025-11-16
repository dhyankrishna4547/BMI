hight=float(input("enter your hight in cm: "))
weight=float(input("enter your weight in kg:"))

BMI = weight / (height/100)**2

print("your BMI is", BMI)

if BMI <=18.4:
    print("you are underwater.")
elif BMI <=24.9: 
    print("you are healthy.")
elif BMI <=29.9:
    print("you are over weight.")
elif BMI <=34.9:
    print("you are severely over weights.")
elif BMI <=39.9:
    print("you are obese.")
else:
     print("you are severly obese.")