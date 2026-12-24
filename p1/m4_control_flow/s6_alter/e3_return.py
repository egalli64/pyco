"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Alter / terminate a loop: the return statement
"""
a_string = "Welcome to Python's world"
print(f"Checking string '{a_string}'\n")


# Preview of functions: returning from inside a loop exits both the loop
# and the function, removing the need for a flag
def print_first_word(s: str) -> None:
    """Print characters up to the first blank"""
    for c in s:
        if c == " ":
            print()
            return
        else:
            print(c, end="")
    print()


print("Return as soon as a blank is found", end=": ")
print_first_word(a_string)

print("No blank found (exits at end)", end=": ")
print_first_word("Hello")
