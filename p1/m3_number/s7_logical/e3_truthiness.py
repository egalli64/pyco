"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Logical operators - truthy / falsy
"""
truthy_string = "Hello"
falsy_int = 0
falsy_string = ""
print(f"truthy_string={truthy_string}, falsy_int={falsy_int}, falsy_string='{falsy_string}'\n")

# "and" / "or" return the deciding operand, not necessarily a bool
print("truthy_string and False?", truthy_string and False)  # False
print("True and falsy_int =", True and falsy_int)  # 0
print("truthy_string and falsy_int =", truthy_string and falsy_int)  # 0
print("None and falsy_int =", None and falsy_int)  # None

print()
print("falsy_int or False?", falsy_int or False)  # False
print("False or falsy_int =", False or falsy_int)  # 0
print("truthy_string or falsy_int =", truthy_string or falsy_int)  # 'Hello'
print("falsy_string or falsy_int =", falsy_string or falsy_int)  # 0

# "not" always returns a bool
print()
print("not falsy_int?", not falsy_int)  # True
print("not truthy_string?", not truthy_string)  # False
