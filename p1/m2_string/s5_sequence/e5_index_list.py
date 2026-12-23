"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence - index() on list
"""
a_list = ["bob", "tom", "kim", "tim"]
print("A list:", a_list)

# searching for an element in a list, assuming that it is there (dangerous!)
target = "tim"
print("Searching for", target, end=" ... ")
pos = a_list.index(target)
print("found at", pos)

# safe search for a possibly non-existing element in a list
target = "zoe"
print("Searching for", target, end=" ... ")
try:
    # index() raises a ValueError if the element is not found
    pos = a_list.index(target)
    print("found at", pos)
except ValueError as e:
    print(e)
