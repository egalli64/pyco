"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Conditional expression: if ... else
"""
import random

value = random.random()
print(f"Different behavior according to a random value in [0.0 ... 1.0): {value}\n")

# using the conditional expression
description = "low" if value < 0.5 else "high"
print("The value is", description)

# same, but using a plain if - else
if value < 0.5:
    description = "low"
else:
    description = "high"
print("The value is", description)
