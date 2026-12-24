"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Alter / terminate a loop: the continue statement
"""
a_string = "Welcome to Python's world"
print(f"Checking string '{a_string}'\n")

print("Skip blanks (continue)", end=": ")
for c in a_string:
    if c == " ":
        continue
    # continue pays off most as loop bodies get deeper (guard-clause style)
    print(c, end="")
print()

# continue can be often avoided
print("Skip blanks (no continue)", end=": ")
for c in a_string:
    if c != " ":
        print(c, end="")
print()

# continue is often better avoided when both branches do real work
print("Skip blanks (no continue /2)", end=": ")
count = 0
for c in a_string:
    if c != " ":
        print(c, end="")
    else:
        count += 1
print(" - Skipped blanks:", count)
