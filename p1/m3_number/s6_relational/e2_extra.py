"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Relational operators - extra
"""
alpha = 12
f_alpha = 12.0
beta = 15
gamma = 27

# Value equality across numeric types
print("alpha == f_alpha?", alpha == f_alpha)  # True
print("True == 1?", True == 1)  # True
print("False == 0?", False == 0)  # True

# Chained comparisons
print("alpha < beta < gamma?", alpha < beta < gamma)  # True

# Floating-point representation pitfall
print("0.1 + 0.2 == 0.3?", 0.1 + 0.2 == 0.3)  # False
