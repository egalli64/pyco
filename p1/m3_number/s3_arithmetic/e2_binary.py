"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Arithmetic operators - binary
"""
a = 10
b = 3
c = 3.0
print(f"a is {a}, b is {b}, c is {c}\n")

# +
print(f"{a} + {b} = {a + b}")  # 13
print(f"{a} + {c} = {a + c}")  # 13.0

# -
print(f"{a} - {b} = {a - b}")  # 7
print(f"{a} - {c} = {a - c}\n")  # 7.0

# *
print(f"{a} * {b} = {a * b}")  # 30
print(f"{a} * {c} = {a * c}")  # 30.0

# **
print(f"{a} ** {b} = {a ** b}")  # 1000
print(f"{a} ** {c} = {a ** c}\n")  # 1000.0

# / true division, always produces a float
print(f"{a} / {b} = {a / b}")  # 3.3333333333333335
print(f"{a} / {c} = {a / c}")  # 3.3333333333333335

# // floor division, round the quotient down, giving an int if both are integers
print(f"{a} // {b} = {a // b}")  # 3
print(f"{a} // {c} = {a // c}\n")  # 3.0

# %
print(f"{a} % {b} = {a % b}")  # 1
print(f"{a} % {c} = {a % c}")  # 1.0
print(f"-{a} % {b} = {-a % b}")  # 2
print(f"-{a} % {c} = {-a % c}\n")  # 2.0

# beware of floating-point representation rounding
d = 2.1
print(f"{c} - {d} = {c - d}\n")  # 3.0 - 2.1 = 0.8999999999999999

# beware of division by zero - on true and floor division, and modulo
try:
    z = a / 0
except ZeroDivisionError as e:
    print("ZeroDivisionError (on int):", e)

try:
    z = c / 0
except ZeroDivisionError as e:
    print("ZeroDivisionError (on float):", e)
