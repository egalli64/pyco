"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Methods - replace
"""
a_string = "Welcome to Python's world"

print("The original string:", a_string)

print("Replacing 'Python' with 'Programming':", a_string.replace("Python", "Programming"))
print("Replacing 'o' with '_':", a_string.replace("o", "_"))
print("Replacing 'o' with '' (remove):", a_string.replace("o", ""))

# the optional count parameter limits how many occurrences are replaced from the beginning
print(f"Replace first twos 'o' only: {a_string.replace('o', '_', 2)}")
