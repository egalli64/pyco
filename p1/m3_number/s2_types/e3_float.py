"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Real numbers (float)
Actually, a float is a binary approximation of a real number
"""
f = 123_456.789e18

print(f"f is {f}, is its type 'float'? {isinstance(f, float)}")
print("f as boolean is", bool(f))

# truncate, toward zero, a float to int (with no overflow error on large values)
print("f as int is", int(f))

# casting from other numeric types to float
print("True as float is", float(True))
# casting an integer to float
print("42 as float", float(42))
