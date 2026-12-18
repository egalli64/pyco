"""
Python Course - Part 5

https://github.com/egalli64/pyco

Module 2 - String

Modify - change case
"""
a_string = "Welcome to Python's world"
print("The original string:", a_string)

print("Upper:", a_string.upper())
print("Lower:", a_string.lower())
# only the first character is upper
print("Capitalize:", a_string.capitalize())
# each word capitalized - beware of apostrophes
print("Title:", a_string.title())
print("Swap case:", a_string.swapcase())

# casefold is stronger than lower: German 'ß' becomes 'ss'
word = "Straße"
print(f"A German word: {word}, lower: {word.lower()}, casefold: {word.casefold()}\n")
