"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

String literals: the format() method
"""
import math

RADIUS = 5

# 1. Using {} as replacement fields in a format string
print("The area of a circle with radius {} is {}".format(RADIUS, math.pi * RADIUS ** 2))
# same result using string concatenation
print("The area of a circle with radius " + str(RADIUS) + " is " + str(math.pi * RADIUS ** 2))

# 2. curly braces are ordinary characters in a normal string
print("This is an open curly brace '{' and this is a close one '}'")

# 3. set precision: the displayed value is rounded when necessary
print("Formatting pi to five decimal places: {:.5f}".format(math.pi))

# 4. dynamically set precision
print("Setting precision dynamically:")
for precision in range(5):
    # nested replacement fields, identified by index: {0} is math.pi, {1} is precision
    print("{0:.{1}f}".format(math.pi, precision))

# 5. a format string can be stored and reused
template = "Hello, {}! You are {} years old."

print(template.format("Alice", 24))
print(template.format("Bob", 42))

# 6. a replacement field could be named
template = "Hello, {name}! You are {age} years old."

print(template.format(name="Alice", age=42))
print(template.format(name="Bob", age=24))
