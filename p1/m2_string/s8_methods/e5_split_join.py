"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Methods - split and join
"""
a_string = "Welcome to Python's world"
print("Original string:", a_string)

# split() a string into a list of substrings (whitespace by default)
words = a_string.split()
print("Split on whitespace:", words)

# using the 'sep' parameter
a_csv_string = "python,sequences,strings"
values = a_csv_string.split(",")
print(f"From '{a_csv_string}' to {values}")

# join() an iterable of strings together on the specified separator
print(" ... ".join(words))
print("|".join(values))
