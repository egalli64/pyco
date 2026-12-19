"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Boolean (bool)
"""
flag = False
print(f"flag value is {flag}, is its type 'bool'? {isinstance(flag, bool)}")

# bool is a subclass of int: True behaves as 1, False as 0 in arithmetic
print("Is flag also an 'int'?", isinstance(flag, int))
print("Multiplying True by 1 gives", True * 1)
print("Multiplying False by 1 gives", False * 1)

# Truthiness / casting to bool
print("Cast to boolean, any non-zero number is True:", bool(42))
print("Cast to boolean, zero is False:", bool(0.0))
