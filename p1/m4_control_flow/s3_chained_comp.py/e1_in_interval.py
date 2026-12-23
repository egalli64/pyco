"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 4 - Control Flow

Chained comparisons - in interval
"""
a = 3
b = 10

print(f"Interval [{a}..{b}]")

# try also 3, 10 (boundaries) or 2, 11 (outside)
x = 5

# checking x in the classic way
if a <= x and x <= b:  # type: ignore[chained-comparisons]
    print(f"The value {x} is inside the interval (classic)")
else:
    print(f"The value {x} is outside the interval (classic)")

# checking x using a chained comparison
if a <= x <= b:
    print(f"The value {x} is inside the interval (chained)")
else:
    print(f"The value {x} is outside the interval (chained)")
