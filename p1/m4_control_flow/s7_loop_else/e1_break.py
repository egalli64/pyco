"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

The loop - else statement
"""

# a_string = "WelcomeToPython'sWorld"
a_string = "Welcome to Python's world"
print(f"Checking string '{a_string}'\n")

# else runs only if the loop finishes without hitting `break`
print("Break as soon as a blank is found (for-else)", end=": ")
for c in a_string:
    if c == " ":
        print()
        break
    else:
        print(c, end="")
else:
    print("\nNormal exit from loop - no blank has been detected in the string\n")

# equivalent without for-else (explicit flag)
print("Break as soon as a blank is found (check flag):", end=" ")
blank_found = False
for c in a_string:
    if c == ' ':
        print()
        blank_found = True
        break
    else:
        print(c, end="")
if not blank_found:
    print("\nNormal exit from loop - no blank has been detected in the string\n")
