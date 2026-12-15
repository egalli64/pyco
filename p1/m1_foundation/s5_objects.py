"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 1 - Foundation

Objects
"""
# binding a few different objects
message = "Hello!"
flag = True
answer = 42
price = 12.21

# 1. get the type of the object
print("Type of message is str:", type(message) == str)
print("Type of flag is bool:", type(flag) == bool)
print("Type of answer is int:", type(answer) == int)
print("Type of price is float:", type(price) == float)

# 2. check if an object is an instance of the expected type
print("Is message a str?", isinstance(message, str))
print("Is message an int?", isinstance(message, int))
print("Is answer either a float or an int?", isinstance(answer, (float, int)))
print("Is answer a str?", isinstance(answer, str))
# bool is a subclass of int
print("Is flag an int?", isinstance(flag, int))

# 3. get the identity of the object bound to the variable
print("message id:", id(message))
print("flag id:", id(flag))
print("answer id:", id(answer))
print("price id:", id(price))

# 4. more variables can be bound the same object
another_message = message
# the "is" operator checks if two names are bound to the same object
print("Same object?", message is another_message)
