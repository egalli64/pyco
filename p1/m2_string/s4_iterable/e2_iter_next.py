"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Iterable - the 'for' loop under the hood:
create an iterator from a string and consume it
"""
a_string = "Hi"
print("A string:", a_string)

# create an iterator from the string
it = iter(a_string)

# consuming the iterator
print("Pull a character at a time from it:")
ch = next(it)
print(ch)

ch = next(it)
print(ch)

# once exhausted, calling next() raises StopIteration to signal the end
try:
    next(it)
except StopIteration:
    print("Iteration finished")
