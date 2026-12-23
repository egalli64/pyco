"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

The match statement: compared against an if
"""
import random

value = random.choice([1, 2, 3, 4, 5, 6])
print(f"A random integer value in [1 ... 6]: {value}\n")

print("Check by if/elif/else statement", end=": ")
if value == 1:
    print("One")
elif value == 2:
    print("Two")
elif value == 3:
    print("Three")
# any other possible value
else:
    print("Other")

print("Check by match/case statement", end=": ")
match value:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    # any other possible value
    case _:
        print("Other")
