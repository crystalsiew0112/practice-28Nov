## BMI Calculator
# underwight: less than 18.5
# normal weight: 18.5 to 24.9
#overweight: 25 to 29.9
#obese: 30 and above

height=float(input("Please key in your height in meter: "))
weight=float(input("Please key in your weight in kg: "))
BMI = round(weight / (height**2),2)
print(BMI)

if BMI <= 18.5:
    print("You are considered as underweight and your bmi is", BMI)
elif BMI <= 24.9:
    print("You are considered as normal weight and your bmi is", BMI)
elif BMI <= 29.9:
    print("You are considered as overweight and your bmi is", BMI)
else:
    print("You are considered as obese and your bmi is", BMI)






## note
# when use input, the value will aotomatically stored as string (str) which treats them as text
# need use code to convert to the format you want such as int or float


## code definiton
# int = whole number
# float = decimal number
# >= to include the number indicated, else if > will exclude the number indicated
# if > elif > else = if more than 1 condition, rmb to use elif

