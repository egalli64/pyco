"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

String literals: single char
"""
# 1. a Python character is actually a string of length 1
s_x = "x"
print('Is s_x a string?', isinstance(s_x, str))
print(s_x, "- no char type in Python, just a string sized one")

# 2. get the Unicode code point of a one-character string
code_x = ord(s_x)
print('Is code_x an integer?', isinstance(code_x, int))
print(code_x, "- Unicode code point")

# 3. convert a Unicode code point into a one-character string
code_grin = 0x1F600
s_grin = chr(code_grin)
print("Grinning face:", hex(code_grin), s_grin)

# 4. escape sequences
s_escape = "a multiline string\n\tis 'useful' to represent \"long\" text\nthat should be read by humans"
print(s_escape)

# 5. the same character can have different Unicode representations
s_precomposed = "\u00e9"  # é (one code point)
s_decomposed = "e\u0301"  # e + combining acute accent (two code points)

print(s_precomposed, "-> length:", len(s_precomposed))
print(s_decomposed, "-> length:", len(s_decomposed))

# they look the same, but they are different!
print("Same value?", s_precomposed == s_decomposed)
