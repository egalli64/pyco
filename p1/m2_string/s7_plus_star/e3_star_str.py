"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequence repetition - string
"""
# repeat a string 3 times - order of operands doesn't matter
message = "hello " * 3
print(message)

# only integer values are supported, other types cause TypeError
try:
    message = 3.4 * "hello "
except TypeError as e:
    print("Repetition requires a string and an integer:", e)

# augmented assignment, same as message = message * 2
message *= 2
print(message)
