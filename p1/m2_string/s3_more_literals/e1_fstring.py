"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

More string literals: f-string
"""
import math

RADIUS = 5

# 1. replacement fields refer to variables and expressions in an f-string
print(f"The area of a circle with radius {RADIUS} is {math.pi * RADIUS ** 2}")
# same result using string concatenation
print("The area of a circle with radius " + str(RADIUS) + " is " + str(math.pi * RADIUS ** 2))

# 2. to print a curly brace in an f-string, just double it
print(f"This is an open curly brace '{{' and this is a close one '}}'")

# 3. set precision: the displayed value is rounded when necessary
print(f"Formatting pi to five decimal places: {math.pi:.5f}")

# 4. dynamically set precision
print("Setting precision dynamically:")
for precision in range(5):
    print(f"Precision {precision}: {math.pi:.{precision}f}")
