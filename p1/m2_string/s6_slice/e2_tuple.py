"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequences - slice on immutable sequence (tuple)
"""
friends = ("bob", "tom", ["kim", "karen", "krug"], "abe", "luc")
print(f"A tuple: {friends}")

# slicing a tuple produces a new tuple (shallow copy): tom, ["kim", ...]
a_slice = friends[1:3]
print(f"Plain slice [1..3): {a_slice}")

# tuples are immutable: trying rebinding an element slot raises TypeError
try:
    a_slice[0] = "tim"
except TypeError as e:
    print(f"TypeError: {e}")

# slices share references to the same object, if the object is mutable (as a list), it could be changed
a_slice[1][0] = "kimi"
print(f"Changing kim to kimi in the slice: {a_slice}")
# Both friends and slice refer to the same object
print(f"The change is also visible in the original tuple: {friends}")
