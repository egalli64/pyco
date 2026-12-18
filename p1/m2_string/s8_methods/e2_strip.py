"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Methods - strip
"""
a_string = "  Welcome to Python's world!  "
print(f"A string: '{a_string}'")

print(f"Left strip: '{a_string.lstrip()}'")
print(f"Right strip: '{a_string.rstrip()}'")
print(f"Full strip: '{a_string.strip()}'")

print(f"Original string is still: '{a_string}'")

# we can pass in the optional chars parameter the characters to be stripped (as it was a set)
banner = "***=== Welcome! ===***"
chars = "*= "
print(f"Banner: '{banner}', chars: '{chars}', stripped: '{banner.strip(chars)}'")
