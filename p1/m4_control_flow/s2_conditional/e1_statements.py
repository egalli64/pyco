"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Conditional statements: if, elif, else
"""
import random

value = random.random()
print(f"Executing different statements according to a random value in [0.0 ... 1.0): {value}\n")

print("* 1. check if value is bigger than 1/2")
# do nothing if condition is False
if value > 0.5:
    print("Close enough to 1")

print("* 2. check if in (1/4 ... 3/4), or else")
# one choice or the other
print("The value", end=" ")
# same as if 1 / 4 < value < 3 / 4: ...
if value > 0.25 and value < 0.75:  # type: ignore[chained-comparisons]
    print("is close enough to 1/2")
else:
    print("is too far away from 1/2")

print("* 3. check if less than 1/3, elif less than 2/3, or else")
# one of the three blocks will be executed
if value < 1 / 3:
    print("Close enough to 0")
elif value < 2 / 3:
    print("Close enough to 1/2")
else:
    print("Close enough to 1")

print("* 4. check if less than 1/2, else pass")
# using 'pass' as placeholder
if value < 1 / 2:
    print("Small value")
else:
    # should do something, but currently I don't know what
    pass
