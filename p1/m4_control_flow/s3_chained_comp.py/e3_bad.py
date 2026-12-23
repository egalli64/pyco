"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Chained comparisons - unreadability
"""
a, b, c = 3, 5, 4

print(f"Check if {a} is positive, {a} is not equal to {b}, and {b} is greater than {c}")
print("All three conditions must hold\n")

if a > 0 and a != b and b > c:
    print(f"The triplet {a}, {b}, {c} is accepted (classic - more readable)")
else:
    print(f"The triplet {a}, {b}, {c} is not accepted (classic - more readable)")

if 0 < a != b > c:
    print(f"The triplet {a}, {b}, {c} is accepted (chained - unreadable)")
else:
    print(f"The triplet {a}, {b}, {c} is not accepted (chained - unreadable)")
