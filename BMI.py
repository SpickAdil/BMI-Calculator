weight = float(input("Enter your weight in Kilograms"))
height = float(input("Enter your height in Meters"))

heightSquar = height**2

BMI = weight/heightSquar
if weight<=0 or height<=0: 
    print("Enter a postive value")
else:
    print("Your BMI is: " , BMI)
