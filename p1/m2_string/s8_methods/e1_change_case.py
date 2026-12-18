"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Methods - change case
"""
a_string = "Welcome to Python's world"
print("The original string:", a_string)

# core case methods: return new strings without modifying the original
print("Uppercased:", a_string.upper())
print("Lowercased:", a_string.lower())

# additional case methods
print("\nCapitalized (only the first character is upper)", a_string.capitalize())
print("Title case (each word capitalized - beware of apostrophes):", a_string.title())
print("Swapped case:", a_string.swapcase())
# strings are immutable
print("The original string is still unchanged:", a_string)

# casefold is stronger than lower: German 'ß' becomes 'ss'
german_word = "Straße"
print(f"\nA German word: {german_word}, lower: {german_word.lower()}, casefold: {german_word.casefold()}\n")
