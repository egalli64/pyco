"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Alter / terminate a loop: the break statement
"""
a_string = "Welcome to Python's world"
print(f"Checking string '{a_string}'\n")

print("Break as soon as a blank is found:", end=" '")
blank_found = False
for c in a_string:
    if c == " ":
        blank_found = True
        break
    else:
        print(c, end="")
print("'")

print(f"{'A' if blank_found else 'No'} blank has been detected!")
