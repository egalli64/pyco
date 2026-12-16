"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence - the len() built-in: each sequence supports len()
Notice that also several non-sequence collections support it
"""
a_string = "Welcome to Python's world"
print(f"The length of '{a_string}' is {len(a_string)}")

# a list is also a sequence
a_list = ["bob", "tom", "kim", "tim"]
print(f"The length of '{a_list}' is {len(a_list)}")

# a set is not a sequence, yet it still supports len()
a_set = {5, 4, 3, 2, 1}
print(f"The length of '{a_set}' is {len(a_set)}")
