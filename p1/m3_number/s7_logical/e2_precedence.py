"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Logical operators - precedence
"""
alpha = True
beta = False
gamma = False
print(f"alpha is {alpha}, beta is {beta} gamma is {gamma}\n")

print("alpha or beta and gamma?", alpha or beta and gamma)  # True  -> a or (b and c)
print("(alpha or beta) and gamma?", (alpha or beta) and gamma)  # False
print("not alpha and beta?", not alpha and beta)  # False -> (not a) and b
print("not (alpha and beta)?", not (alpha and beta))  # True
