"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

While loop - condition-driven
"""
import random

# 1. loop while n is odd (remember that 0 is even)
n = 15
print("Halving while odd", end=": ")
while n % 2 == 1:
    print(n, end=" ")
    n //= 2
print(f"(loop terminated with n = {n})")

# 2. accumulate up to the given limit
limit = 20
total = 0
step = 1
print("Add up to limit", limit, end=": ")
while total + step <= limit:
    total += step
    print(total, end=" ")
    step += 1
print(f"(loop terminated with total = {total} and step = {step})")

# 3. loop with a random condition + safety cap
attempts = 0
max_attempts = 10
rolled = 0
print("Roll until 6 (or cap)", end=": ")
while rolled != 6 and attempts < max_attempts:
    rolled = random.randint(1, 6)
    attempts += 1
    print(rolled, end=" ")
print(f"(hit = {rolled == 6}, attempts = {attempts})")
