"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence - the operator []
"""
a_string = "Welcome to Python's world"
print("A string:", a_string)

# positive and negative indexing for the first character
print(f"Its first character (index = 0) is '{a_string[0]}'")
print(f"Same (index = -len): '{a_string[-len(a_string)]}'")

# negative and positive indexing for the last character
print(f"Its last character (index = -1) is '{a_string[-1]}'")
print(f"Same (len - 1): '{a_string[len(a_string) - 1]}'")

# if the index is out of bound, an IndexError is raised
try:
    print("The char at index 42 is:", a_string[42])
except IndexError as e:
    print("IndexError:", e)

# item assignment via [] works on mutable sequences, but raises TypeError on strings
try:
    a_string[0] = "X"
except TypeError as e:
    print("TypeError:", e)
