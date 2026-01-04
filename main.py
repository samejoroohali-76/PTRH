# Activity 1
number = int(input("Enter a number: "))
print("You have entered number:", number)
if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
    print("byebye")
# Activity 2
height = float(input("Enter your height in cm: "))
weight = float(input("Enter your weight in kg: "))
BMI = weight / (height / 100) ** 2
print("Your BMI is:", BMI)
if BMI < 18.5:
    print("You are underweight.")
elif BMI < 25:
    print("You are normal weight.")
elif BMI < 30:
    print("You are overweight.")
elif BMI < 35:
    print("You are severely overweight.")
elif BMI < 40:
    print("You are obese class I.")
else:
    print("You are obese.")
# Activity 3
number = int(input("Enter a number: "))
if number > 50:
    print("The number is greater than 50.")
    if number % 2 == 0:
        print("and it is even too.")
    else:
        print("The number is odd too.")
else:
    print("The number is less than 50.")        

# Activity 4
import datetime
current_time = datetime.datetime.now()
print("Current time:", current_time)

import calendar
print(calendar.calendar(2026))