"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 1 - Foundation

Variables - None
"""
# 1. x is bound to an integer object
x = 42
print("The value of x is", x, end=", ")
# noinspection string-conversion-without-dunder-method
print("and its type is", type(x))

# 2. rebind x to None - the special object representing the absence of a value
x = None

print("Now the value of x is", x, end=", ")
# noinspection string-conversion-without-dunder-method
print("and its type is", type(x))

# 3. in a boolean context, None is considered False
if not x:
    print("The object bound to x is falsy (it could be None)")

# 4. "is" is the preferred way to check against None
if x is None:
    print("The object bound to x is None")

# 5. "==" works too, but is not considered idiomatic
# noinspection PyComparisonWithNone
if x == None:
    print("The equality comparison of x against None succeed")

# 6. None is a singleton
y = None
if x is y:
    print("x and y are bound to the same object (None)")
