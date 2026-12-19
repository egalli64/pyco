"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Methods - find and count
"""
a_string = "Welcome to Python's world"
print("The searched string:", a_string)

# find() returns the first index, or -1 if absent (no ValueError)
index = a_string.find("Python")
print("Python first occurrence found at index", index)

index = a_string.find("Java")
print("Java not found in the string:", index)

# count() always return a non-negative integer
n = a_string.count("o")
print(f"There are {n} occurrences of 'o' in the string")
n = a_string.count("ox")
print(f"There are {n} occurrences of 'ox' in the string")

# optional start / end bounds
start = 10
end = 23
index = a_string.find("o", start, end)
n = a_string.count("o", start, end)
print(f"First 'o' in interval [{start}, {end}) at {index}, count: {n}")
