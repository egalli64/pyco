"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 1 - Foundation

Write to standard output (stdout), also known as console
"""
# 1. plain print to stdout
print("This is a single string: Hello, Python!")

# 2. print more arguments, by default separated by a single space
print("First argument", "Second argument")

# 3. use a given separator between arguments by the keyword argument sep
print("First argument", "Second argument", sep="_")

# 4. use a given end to the string instead of the default newline
print("Hello", end=", ")
print("Python!", end="")

# 5. print just a newline
print()

# 6. using both "sep" and "and", and an explict newline by "\n"
print("Python", "is", "fun", sep="... ", end="!\n")
