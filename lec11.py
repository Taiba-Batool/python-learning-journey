"""
Name : Taiba batool
Roll : 5907
Topic of Exercise : Functions
Day : 11
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/11_Day_Functions/11_functions.md

"""

# Question 1:
# Declare a function add_two_numbers. It takes two parameters and it returns a sum.

def add_two_numbers(num1, num2):
    return num1 + num2

print(add_two_numbers(5, 3))


# Question 2:
# Write a function that calculates the area of a circle.
# Formula: area = pi x r x r

def area_of_circle(r):
    pi = 3.14
    return pi * r * r

print(area_of_circle(5))


# Question 3:
# Write a function called add_all_nums which takes arbitrary number of arguments
# and sums all the arguments. Check if all arguments are numbers.

def add_all_nums(*nums):
    total = 0

    for num in nums:
        if not isinstance(num, (int, float)):
            return "All arguments must be numbers."

        total += num

    return total

print(add_all_nums(2, 3, 5, 10))
print(add_all_nums(2, "hello", 5))


# Question 4:
# Write a function which converts Celsius to Fahrenheit.
# Formula: F = (C x 9/5) + 32

def convert_celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit

print(convert_celsius_to_fahrenheit(25))


# Question 5:
# Write a function called check_season.
# It takes a month parameter and returns the season:
# Autumn, Winter, Spring or Summer.

def check_season(month):
    month = month.lower()

    if month in ["september", "october", "november"]:
        return "Autumn"
    elif month in ["december", "january", "february"]:
        return "Winter"
    elif month in ["march", "april", "may"]:
        return "Spring"
    elif month in ["june", "july", "august"]:
        return "Summer"
    else:
        return "Invalid month"

print(check_season("December"))


# Question 6:
# Write a function called calculate_slope which returns
# the slope of a linear equation.
# Formula: slope = (y2 - y1) / (x2 - x1)

def calculate_slope(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)

print(calculate_slope(1, 2, 3, 6))


# Question 7:
# Write a function which calculates the solution set
# of a quadratic equation: ax² + bx + c = 0.

import math

def solve_quadratic_eqn(a, b, c):
    discriminant = b ** 2 - 4 * a * c

    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        return x1, x2

    elif discriminant == 0:
        x = -b / (2 * a)
        return x

    else:
        return "No real solutions"

print(solve_quadratic_eqn(1, -5, 6))


# Question 8:
# Declare a function named print_list.
# It takes a list as a parameter and prints each element of the list.

def print_list(items):
    for item in items:
        print(item)

print_list(["Apple", "Banana", "Mango"])


# Question 9:
# Declare a function named reverse_list.
# It takes a list as a parameter and returns the reverse of the list.
# Use loops.

def reverse_list(items):
    reversed_list = []

    for i in range(len(items) - 1, -1, -1):
        reversed_list.append(items[i])

    return reversed_list

print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))


# Question 10:
# Declare a function named capitalize_list_items.
# It takes a list and returns a capitalized list of items.

def capitalize_list_items(items):
    capitalized = []

    for item in items:
        capitalized.append(item.capitalize())

    return capitalized

print(capitalize_list_items(["apple", "banana", "mango"]))


# Question 11:
# Declare a function named add_item.
# It takes a list and an item and returns the list
# with the item added at the end.

def add_item(items, item):
    items.append(item)
    return items

food_stuff = ["Potato", "Tomato", "Mango", "Milk"]
print(add_item(food_stuff, "Meat"))

numbers = [2, 3, 7, 9]
print(add_item(numbers, 5))


# Question 12:
# Declare a function named remove_item.
# It takes a list and an item and returns the list
# with the item removed.

def remove_item(items, item):
    items.remove(item)
    return items

food_stuff = ["Potato", "Tomato", "Mango", "Milk"]
print(remove_item(food_stuff, "Mango"))

numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))


# Question 13:
# Declare a function named sum_of_numbers.
# It takes a number and adds all the numbers in that range.

def sum_of_numbers(n):
    total = 0

    for i in range(n + 1):
        total += i

    return total

print(sum_of_numbers(5))
print(sum_of_numbers(10))
print(sum_of_numbers(100))


# Question 14:
# Declare a function named sum_of_odds.
# It takes a number and adds all the odd numbers in that range.

def sum_of_odds(n):
    total = 0

    for i in range(n + 1):
        if i % 2 != 0:
            total += i

    return total

print(sum_of_odds(10))


# Question 15:
# Declare a function named sum_of_even.
# It takes a number and adds all the even numbers in that range.

def sum_of_even(n):
    total = 0

    for i in range(n + 1):
        if i % 2 == 0:
            total += i

    return total

print(sum_of_even(10))
