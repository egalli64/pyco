"""
Python Course - Part 2

https://github.com/egalli64/pyco

Module 1 - List

Non-homogeneous literal definition
"""
xs = ["hello", 23.34, False]

# Elements are object references, each slot can point to a different type
for x in xs:
    print(f"{x}, {type(x)}")
