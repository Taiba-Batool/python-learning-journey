"""
Name : Taiba batool
Roll : 5907

Topic of Exercise : Dictionaries
Day : 8
link : https://github.com/Asabeneh/30-Days-Of-Python/blob/master/08_Day_Dictionaries/08_dictionaries.md
"""

# Questions:
# 1. Create an empty dictionary called dog.
# 2. Add name, color, breed, legs, and age to the dog dictionary.
# 3. Create a student dictionary with the required keys.
# 4. Get the length of the student dictionary.
# 5. Get the skills value and check its data type.
# 6. Add one or two skills to the skills list.
# 7. Get the dictionary keys as a list.
# 8. Get the dictionary values as a list.
# 9. Change the dictionary to a list of tuples using items().
# 10. Delete one item from the dictionary.
# 11. Delete one of the dictionaries.


# 1–2. Create dog dictionary and add its details
dog = {}
dog["name"] = "Buddy"
dog["color"] = "Brown"
dog["breed"] = "Labrador"
dog["legs"] = 4
dog["age"] = 3

print("Dog dictionary:", dog)


# 3. Create a student dictionary with the required keys
student = {
    "first_name": "Taiba",
    "last_name": "batool",
    "gender": "female",
    "age": 20,
    "marital_status": "Single",
    "skills": ["Python", "Communication"],
    "country": "Pakistan",
    "city": "Rawalpindi",
    "address": {
        "street": "1D lawyer town",
        "house_number": 42
    }
}

print("Student dictionary:", student)


# 4. Get the length of the student dictionary
print("Length of student dictionary:", len(student))


# 5. Get the skills value and check its data type
skills = student["skills"]
print("Skills:", skills)
print("Data type of skills:", type(skills))


# 6. Add two skills to the skills list
student["skills"].append("Problem Solving")
student["skills"].append("Teamwork")
print("Updated skills:", student["skills"])


# 7. Get the dictionary keys as a list
student_keys = list(student.keys())
print("Student keys:", student_keys)


# 8. Get the dictionary values as a list
student_values = list(student.values())
print("Student values:", student_values)


# 9. Change the dictionary items to a list of tuples
student_items = list(student.items())
print("Student items as a list of tuples:", student_items)


# 10. Delete one item from the student dictionary
student.pop("marital_status")
print("Student dictionary after deleting marital_status:", student)


# # 11. Delete the dog dictionary
# del dog
