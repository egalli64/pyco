"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence - the operator [] on list
"""
a_list = ["bob", "tom", "kim", "tim"]
print("A list:", a_list)

# positive and negative indexing for the first element
print(f"Its first element (index = 0) is '{a_list[0]}'")
print(f"Same (index = -len): '{a_list[-len(a_list)]}'")

print(f"Its last element (index = -1) is '{a_list[-1]}'")
print(f"Same (len - 1): '{a_list[len(a_list) - 1]}'")

# a list of string is a sequence of sequences
print(f"The first character in the first element of {a_list} is '{a_list[0][0]}'")
print(f"The last character in the last element of {a_list} is '{a_list[-1][-1]}'")

# if the index is out of bound, an IndexError is raised
try:
    print("The element at index 42 is:", a_list[42])
except IndexError as e:
    print("IndexError:", e)

# item assignment via [] modifies a mutable sequence in place
a_list[0] = "joe"
print("Update list:", a_list)
