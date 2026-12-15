"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 1 - Foundation

Read from standard input (stdin), usually the keyboard
"""
# 1. print a prompt to standard output (notice, no newline is printed), get back the user input
name = input("What's your name? ")
print("Hello,", name)

# 2. I expect an integer, but input() always returns a string
s = input("How old are you? ")

# 3. convert the string to int - beware that if the string is not a valid integer you get a ValueError!
age = int(s)

# 4. print() knows how to manage integers, too
print("I wonder if you are really", age, "or you are just kidding?")
