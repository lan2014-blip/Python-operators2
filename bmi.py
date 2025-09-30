weight=float(input,("enter your weight in kg"))
height=float(input,("enter your height in cm"))

bmi=weight/(height/100)**2

if bmi<=18.5:
    print("you are underweight")
elif bmi<=24.5:
    print("you are healthy")
elif bmi<=29.9:
    print("you are overweight")
elif bmi<=34.9:
    print("you are obese")
elif bmi<=39.9:
    print("you are severly obese")