"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Immutable vs. mutable sequence - 'del' statement
"""
a_string = "Welcome to Python's world"
print("A string:", a_string)

# strings are immutable sequences, so item deletion raises TypeError
try:
    del a_string[2]
except TypeError as e:
    print(f"TypeError: {e}\n")

# list is a mutable sequence, it supports 'del'
a_list = ["bob", "tom", "kim", "tim"]
print("A list:", a_list)

del a_list[2]
print("After deleting the element in position 2:", a_list)
print("Be careful with indices ...", end=" ")
try:
    del a_list[42]
except IndexError as e:
    print(f"IndexError: {e}")
