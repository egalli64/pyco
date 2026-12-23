"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

The match statement: multiple values in case by '|' (or)
"""
import random

value = random.choice([1, 2, 3, 4, 5, 6, 7, 8])
print(f"A random integer value in [1 ... 8]: {value}\n")

match value:
    # both 1 and 2 match here
    case 1 | 2:
        print("Very low value")
    # 3, 4, or 5 match here
    case 3 | 4 | 5:
        print("Low/medium value")
    # 6 matches here
    case 6:
        print("High value")
    # wildcard fallback
    case _:
        print("Very high value")
