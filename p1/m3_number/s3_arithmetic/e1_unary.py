"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Arithmetic operators - unary
"""
# on int
x = 4
print("x is", x)

y = +x
print("  If y = +x, its value is", y)  # 4
y = -x
print("  If y = -x, its value is", y)  # -4

# on float
x = 4.2
print("x is", x)

y = +x
print("  If y = +x, its value is", y)  # 4.2
y = -x
print("  If y = -x, its value is", y)  # -4.2

# on bool (promotes to int)
x = True
print("x is", x)

y = +x
print("  If y = +x, its value is", y)  # 1
y = -x
print("  If y = -x, its value is", y)  # -1
