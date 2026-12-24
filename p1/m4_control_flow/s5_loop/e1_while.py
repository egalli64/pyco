"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

While loop
"""
# 1. plain counter loop
print("Values in [0..10)", end=": ")
i = 0
while i < 10:
    print(i, end=" ")
    i += 1
print()

# 2. custom step
print("Even values in [0..10)", end=": ")
i = 0
while i < 10:
    print(i, end=" ")
    i += 2
print()

# 3. countdown
print("Countdown from 5", end=": ")
n = 5
while n > 0:
    print(n, end=" ")
    n -= 1
print("\n")

# 4. index-based scan over a string
s = "Python"
print(f"Characters in '{s}'", end=": ")
i = 0
while i < len(s):
    print(f"'{s[i]}'", end=" ")
    i += 1
print()
