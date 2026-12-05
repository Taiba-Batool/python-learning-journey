"""
Name : Taiba batool
Roll : 5907

Topic of Exercise : Modules
Day : 12
link :https://github.com/Asabeneh/30-Days-Of-Python/blob/master/12_Day_Modules/12_modules.md

"""

# Level 1


# 1. Write a function which generates a six digit/character random_user_id.
# Example:
# print(random_user_id())
# Output: 1ee33d

import random
import string

def random_user_id():
    characters = string.ascii_letters + string.digits
    user_id = ''.join(random.choice(characters) for _ in range(6))
    return user_id

print(random_user_id())


# 2. Write a function named user_id_gen_by_user.
# It takes two inputs:
# - number of characters
# - number of IDs to generate
# Example input: 5 5
# It should generate 5 IDs, each containing 5 characters.

def user_id_gen_by_user():
    number_of_characters = int(input("Enter number of characters: "))
    number_of_ids = int(input("Enter number of IDs: "))

    characters = string.ascii_letters + string.digits

    for i in range(number_of_ids):
        user_id = ''.join(
            random.choice(characters)
            for _ in range(number_of_characters)
        )
        print(user_id)

user_id_gen_by_user()


# 3. Write a function named rgb_color_gen.
# It generates an RGB color.
# Each value should be between 0 and 255.
# Example:
# rgb(125,244,255)

def rgb_color_gen():
    red = random.randint(0, 255)
    green = random.randint(0, 255)
    blue = random.randint(0, 255)

    return f"rgb({red},{green},{blue})"

print(rgb_color_gen())


# Level 2


# 4. Write a function list_of_hexa_colors.
# It returns any number of hexadecimal colors in a list.
# Example:
# ['#a3e12f', '#03ed55', '#eb3d2b']

def list_of_hexa_colors(number):
    colors = []

    for i in range(number):
        color = '#' + ''.join(
            random.choice('0123456789abcdef')
            for _ in range(6)
        )
        colors.append(color)

    return colors

print(list_of_hexa_colors(3))


# 5. Write a function list_of_rgb_colors.
# It returns any number of RGB colors in a list.

def list_of_rgb_colors(number):
    colors = []

    for i in range(number):
        red = random.randint(0, 255)
        green = random.randint(0, 255)
        blue = random.randint(0, 255)

        color = f"rgb({red},{green},{blue})"
        colors.append(color)

    return colors

print(list_of_rgb_colors(3))


# 6. Write a function generate_colors.
# It can generate any number of hexadecimal or RGB colors.
#
# generate_colors('hexa', 3)
# generate_colors('hexa', 1)
# generate_colors('rgb', 3)
# generate_colors('rgb', 1)

def generate_colors(color_type, number):
    colors = []

    if color_type == 'hexa':
        for i in range(number):
            color = '#' + ''.join(
                random.choice('0123456789abcdef')
                for _ in range(6)
            )
            colors.append(color)

    elif color_type == 'rgb':
        for i in range(number):
            red = random.randint(0, 255)
            green = random.randint(0, 255)
            blue = random.randint(0, 255)

            color = f"rgb({red},{green},{blue})"
            colors.append(color)

    return colors


print(generate_colors('hexa', 3))
print(generate_colors('hexa', 1))
print(generate_colors('rgb', 3))
print(generate_colors('rgb', 1))


# Level 3


# 7. Call your function shuffle_list.
# It takes a list as a parameter and returns a shuffled list.

def shuffle_list(my_list):
    random.shuffle(my_list)
    return my_list

numbers = [1, 2, 3, 4, 5]
print(shuffle_list(numbers))


# 8. Write a function which returns an array of seven random numbers
# in a range of 0-9.
# All the numbers must be unique.

def seven_unique_random_numbers():
    numbers = random.sample(range(10), 7)
    return numbers

print(seven_unique_random_numbers())
