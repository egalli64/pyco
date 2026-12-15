"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 1 - Foundation

Variables are names
"""
# 1. bind an object to a (meaningful) name
user_id = 99

# 2. access the object bound to the variable
print("The variable user_id:", user_id)

# 3. by convention, uppercase names represent constants
ANSWER = 42
print("ANSWER is meant to be a constant:", ANSWER)

# 4. another variable bound to the same object
other = user_id
print("The variable other:", other)

# 5. integers are immutable: changing the value means rebinding the variable to a new object
other += 1
print("Now other is", other)
print("But user_id still refers to", user_id)

# 6. using an undefined name raises a NameError
# print(message)

# 7. the same variable can refer to an integer at one point and a string later
other = "Hello"
print("Now other is:", other)
