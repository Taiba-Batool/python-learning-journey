"""
Name : Taiba batool
Roll : 5907

Topic of Exercise : Conditionals
Day : 9
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/09_Day_Conditionals/09_conditionals.md
"""
#1.Age to learn drive
# Get the user's age. If the age is 18 or older, tell them they are old enough to learn to drive.
# If the age is below 18, tell them how many more years they need to wait.

age = int(input("Enter your age: "))

if age >= 18:
    print("You are old enough to learn to drive.")
else:
    years = 18 - age
    print(f"You need {years} more years to learn to drive.")
#2. Compare my age and your age
# Compare my_age and your_age.
# Print who is older and the difference in years.
# If both ages are the same, print that we are the same age.

my_age = 25
your_age = int(input("Enter your age: "))

if your_age > my_age:
    difference = your_age - my_age
    if difference == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {difference} years older than me.")

elif your_age < my_age:
    difference = my_age - your_age
    if difference == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {difference} years older than you.")

else:
    print("We are the same age.")
#3. Compare two numbers
# Get two numbers from the user.
# Check whether a is greater than b, smaller than b, or equal to b.

a = int(input("Enter number one: "))
b = int(input("Enter number two: "))

if a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{a} is smaller than {b}")
else:
    print(f"{a} is equal to {b}")
#4. Give grade according to score
# Give a grade to students according to their scores.
# 90-100 = A
# 80-89 = B
# 70-79 = C
# 60-69 = D
# 0-59 = F

score = int(input("Enter your score: "))

if score >= 90 and score <= 100:
    print("A")
elif score >= 80 and score <= 89:
    print("B")
elif score >= 70 and score <= 79:
    print("C")
elif score >= 60 and score <= 69:
    print("D")
elif score >= 0 and score <= 59:
    print("F")
else:
    print("Invalid score")
#5. Find the season according to month
# Get the month from the user and check which season it belongs to.
# September, October, November = Autumn
# December, January, February = Winter
# March, April, May = Spring
# June, July, August = Summer

month = input("Enter month: ").capitalize()

if month in ["September", "October", "November"]:
    print("Autumn")
elif month in ["December", "January", "February"]:
    print("Winter")
elif month in ["March", "April", "May"]:
    print("Spring")
elif month in ["June", "July", "August"]:
    print("Summer")
else:
    print("Invalid month")
#6. Add a fruit if it does not exist
# Check if the given fruit exists in the list.
# If the fruit does not exist, add it to the list.
# If the fruit already exists, print a message.

fruits = ['banana', 'orange', 'mango', 'lemon']

fruit = input("Enter a fruit: ").lower()

if fruit not in fruits:
    fruits.append(fruit)
    print(fruits)
else:
    print("That fruit already exists in the list")