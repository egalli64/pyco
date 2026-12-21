"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Assignment - statement and expression
"""
# The assignment statement
a = 2
b = 3

x = a
print("x is", x)

# Chained assignment - fine for immutable values like numbers
x = y = b
print(f"Assigning a value to x ({x}) and y ({y})")

# Assignment is a statement, not an expression: this is a SyntaxError
# x = 30 + (y = 12)

# Assignment expression (walrus operator) binds and returns a value
x = b + (y := a)
print(f"Assigning values to x ({x}) and y ({y})")

# Standalone walrus without parentheses raises a SyntaxError
# x := a

# Ugly and rarely useful as a standalone statement
(x := a)  # type: ignore
print("Now x is", x)
