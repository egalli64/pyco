"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence - index()
"""
a_string = "Welcome to Python's world"
print("A string:", a_string)

# searching for substring in a string, assuming that it is there (dangerous!)
target = "o"
print("Searching for", target, end=" ... ")
pos = a_string.index(target)
print("found at", pos)

# safe search for a possibly non-existing substring in a string
target = "ol"
print("Searching for", target, end=" ... ")
try:
    # index() raises a ValueError if the substring is not found
    pos = a_string.index(target)
    print("found at", pos)
except ValueError as e:
    print(e)
