"""
Python Course - Part 2

https://github.com/egalli64/pyco

Module 1 - List

Literal definition
"""
# a list of friends
friends = ["bob", "tom", "kim"]
print("A list:", friends)

# sized sequences expose their element count via len()
print("Its length:", len(friends))

# zero-based indexing from the front and back
print("Its first element:", friends[0])
print("Its last element (windy version):", friends[len(friends) - 1])
print("Its last element (negative index shorthand):", friends[-1])

# boundary check: valid indices are [-len ... len - 1]
try:
    print(friends[3])
except IndexError as e:
    print("Out of bounds index leads to IndexError:", e)
