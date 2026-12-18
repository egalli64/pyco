"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence concatenation - list and tuple
"""
l_one = ["bob", "tom"]
l_two = ["kim", "tim"]
print(f"l_one is {l_one}, l_two is {l_two}")

# concatenate two lists into a new list
l_concat = l_one + l_two
print("l_concat is", l_concat)

# by += the left-hand list is extended in place
l_one += ["zoe"]
print(f"after '+=', l_one is: {l_one}\n")

t_one = ("bob", "tom")
t_two = ("kim", "tim")
print(f"t_one is {t_one}, t_two is {t_two}")

# Concatenate two tuples into a new tuple
t_concat = t_one + t_two
print("t_concat is", t_concat)

# by += the left-hand name rebinds to a newly created tuple
t_one += ("zoe",)
print(f"after '+=', t_one is: {t_one}\n")

# Cannot concatenate two different sequence types
try:
    bad_combo = l_one + t_one
except TypeError as e:
    print("Can't mix different types:", e)
