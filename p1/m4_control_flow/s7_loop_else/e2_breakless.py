"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

The loop - else statement (no-break check)
"""
a_string = "Welcome to Python's world"
print(f"Working on string '{a_string}'\n")

# Let's stress the fact that, without a 'break', 'else' always runs after normal completion
for c in a_string:
    print(f"'{c}'", end=" ")
else:
    print("\nAll characters processed")
