"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

For loop
"""
# 1. plain counter loop
print("Values in [0..10)", end=": ")
for i in range(10):
    print(i, end=" ")
print()

# 1.2 explicit start and stop
print("Values in [5..10)", end=": ")
for i in range(5, 10):
    print(i, end=" ")
print()

# 2. custom step
print("Even values in [0..10)", end=": ")
for i in range(0, 10, 2):
    print(i, end=" ")
print()

# 3. countdown
print("Countdown from 5", end=": ")
for i in range(5, 0, -1):
    print(i, end=" ")
print("\n")

# 4. scan over a string
s = "Python"
print(f"Characters in '{s}' (by index)", end=": ")
for i in range(len(s)):
    print(f"'{s[i]}'", end=" ")
print()

# 4.2 direct iteration over a string (preferred)
print(f"For each character in '{s}' (direct)", end=": ")
for c in s:
    print(f"'{c}'", end=" ")
print()
