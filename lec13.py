"""
Name : Taiba batool
Roll : 5907

Topic of Exercise : list of comprehension
Day : 13
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/13_Day_List_comprehension/13_list_comprehension.md
"""


# Exercises: Day 13


# 1. Filter only negative and zero in the list using list comprehension

numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

result = [x for x in numbers if x <= 0]

print(result)



# 2. Flatten the following list of lists to a one dimensional list

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

result = [number for sublist in list_of_lists for number in sublist]

print(result)



# 3. Using list comprehension create the following list of tuples

result = [(i, 1, i, i**2, i**3, i**4, i**5) for i in range(11)]

print(result)



# 4. Flatten the following list to a new list

countries = [[('Finland', 'Helsinki')],
             [('Sweden', 'Stockholm')],
             [('Norway', 'Oslo')]]

result = [[country.upper(), country[:3].upper(), city.upper()]
          for item in countries
          for country, city in item]

print(result)



# 5. Change the following list to a list of dictionaries

countries = [[('Finland', 'Helsinki')],
             [('Sweden', 'Stockholm')],
             [('Norway', 'Oslo')]]

result = [{'country': country.upper(), 'city': city.upper()}
          for item in countries
          for country, city in item]

print(result)




# 6. Change the following list of lists to a list of concatenated strings

names = [[('Asabeneh', 'Yetayeh')],
         [('David', 'Smith')],
         [('Donald', 'Trump')],
         [('Bill', 'Gates')]]

result = [first + ' ' + last
          for item in names
          for first, last in item]

print(result)


# 7. Write a lambda function which can solve a slope
#    or y-intercept of linear functions

slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)

y_intercept = lambda x, y, m: y - (m * x)

m = slope(2, 3, 4, 7)
b = y_intercept(2, 3, m)

print("Slope:", m)
print("Y-intercept:", b)

