"""
Python Course - Part 2

https://github.com/egalli64/pyco

Module 1 - List

Matrix literal definition
"""
# a square matrix
xs = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Square matrix:", xs)
print("The central element:", xs[1][1])

# a triangular list
xs = [[1], [2, 3], [4, 5, 6], [7, 8, 9, 10]]
print("Triangular list:", xs)
print("The bottom right element (positive indexing):", xs[3][3])
print("The bottom right element (negative indexing):", xs[-1][-1])
