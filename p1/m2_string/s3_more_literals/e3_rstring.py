"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

String literals: raw string (disable interpreting backslash as escape)
"""
# 1. Raw string for Windows file path
win_path = r"C:\temp\logs\next"
print("This is a Windows path:", win_path)

# using escaped backslashes we get the same result
win_path_esc = "C:\\temp\\logs\\next"
print("Same result:", win_path_esc == win_path)

# without escaping, \t and \n are interpreted as escape sequences
bad_win_path = "C:\temp\logs\next"
print("This is an incorrect path:", bad_win_path, "\n")

# 2. Raw string for regular expressions
regex = r"\bcat\b"
print("This is a regular expression:", regex)

regex_esc = "\\bcat\\b"
print("Same result:", regex_esc == regex)

bad_regex = "\bcat\b"
print("This is an incorrect regex:", bad_regex)
