"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequences - 'del' on slice
"""
a_string = "slartibartfast"
print("A string:", a_string)

# strings are immutable sequences, slice deletion raises TypeError
try:
    del a_string[1:3]
except TypeError as e:
    print("TypeError:", e)

a_list = ["bob", "tom", "kim", "tim"]
print("A list:", a_list)

# lists are mutable sequences, slice deletion removes items in place
del a_list[1:3]
print("After slice 'del' on the mutable sequence:", a_list)

# bad indices in slice lead to no match, no error, no effect
del a_list[42:25]
print("After bad slice 'del' (no changes):", a_list)
