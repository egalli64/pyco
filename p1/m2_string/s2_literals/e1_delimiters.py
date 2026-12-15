"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

String literals: delimiters
"""
# 1. string literals delimited by single quotes
s1 = 'a string'
print('Is s1 a string?', isinstance(s1, str))
print('The s1 value is:', s1, '\n')

# 2. string literals delimited by double quotes
s2 = "another string"
print("Is s2 a string?", isinstance(s2, str))
print("The s2 value is:", s2, "\n")

# 3. a string literal delimited by triple quotes
s3 = """a multiline string
is useful to represent a long text
that should be read by humans"""
print("Is s3 a string?", isinstance(s3, str))
print("The s3 value is:", s3)
