"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence concatenation - string
"""
a = "alpha"
b = "beta"
print(f"a is {a}, b is {b}")

# concatenate two strings into a new string
s = a + b
print("After 's = a + b', s is:", s)

# augmented assignment rebinds left-hand variable to the new concatenated string
s += b
print("After 's += b', s is:", s)

# concatenate multiple string literals left to right
message = "Resistance" + " is " + "useless"
print("Concatenating multiple strings:", message)

try:
    # can't concatenate string and non-string
    message = "it is not " + 2 + " late"
except TypeError as e:
    print("Can't mix different types:", e)
