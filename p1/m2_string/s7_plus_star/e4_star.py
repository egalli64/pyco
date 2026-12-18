"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence repetition - list and tuple
"""
a_list = ["a", "b"]
repeated_list = a_list * 2
print("a_list * 2 is", repeated_list)

# *= on a list repeats its items in place
a_list *= 2
print(f"a_list *= 2 is {a_list}\n")

# !!! pitfall: [[0]] * 3 creates 3 references to the SAME inner list (not 3 separate lists) !!!
grid = [[0]] * 3
print("Pitfall - initial grid:", grid)
grid[0].append(1)
print(f"Pitfall - expecting to change just row 0, but changes every row: {grid}\n")

###
a_tuple = ("x", "y")
repeated_tuple = a_tuple * 3
print("a_tuple * 3 is", repeated_tuple)

# *= on a tuple creates a new tuple and rebinds the variable
a_tuple *= 2
print("a_tuple *= 2 is", a_tuple)

# only integer values are supported, other types cause TypeError
try:
    bad_repeat = a_tuple * 1.5
except TypeError as e:
    print("Repetition requires a sequence and an integer:", e)
