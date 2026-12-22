"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Logical operators - short-circuiting: right-hand side is skipped when the result is already known
"""
divisor = 0
safe_check = divisor != 0 and (10 / divisor) > 2
print("Short-circuiting on 'and' leads to", safe_check)  # False

fallback = "Divisor is zero!" or (10 / divisor)
print("Short-circuiting on 'or' leads to", fallback)  # "Divisor is zero!"
