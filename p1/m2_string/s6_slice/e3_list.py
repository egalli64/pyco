"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequences - slice on list
"""
friends = ["bob", "tom", "kim", "abe", "luc"]
print(f"A list: {friends}")

# slicing a list produces a new list (shallow copy): tom, kim
a_slice = friends[1:3]
print(f"A slice [1..3): {a_slice}")

# rebinding an element in the new list affects only the slice ...
a_slice[0] = "tim"
print(f"A change in the slice: {a_slice}")

# ... leaving the original list unchanged
print(f"There is no change in the original list: {friends}")
