"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Chained comparisons - monotonic triplet
"""
# try also something like 3, 3, 8 (equal) or 3, 8, 7 (out of order)
a, b, c = 3, 7, 8

# checking a triplet in the classic way
if a <= b and b <= c:  # type: ignore[chained-comparisons]
    print(f"The triplet {a}, {b}, {c} is in non-decreasing order (classic)")
else:
    print(f"The triplet {a}, {b}, {c} is not in non-decreasing order (classic)")

# checking triplet using a chained comparison
if a <= b <= c:
    print(f"The triplet {a}, {b}, {c} is in non-decreasing order (chained)")
else:
    print(f"The triplet {a}, {b}, {c} is not in non-decreasing order (chained)")
