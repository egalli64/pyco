"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 3 - Numeric types

Integer (int)
"""
value = -42
print(f"value is {value}, is its type 'int'? {isinstance(value, int)}")
print("value as boolean is", bool(value))

# binary 10 is decimal 2
print("The binary number 0b10 has decimal representation", 0b10)

# underscores in literal numerics are ignored by Python and help group digits
# octal 12_345_670 is decimal 2_739_128
print("The octal number 0o12345670 has decimal representation", 0o12_345_670)
# hexadecimal 0x1234567890ABCDEF is decimal 1_311_768_467_294_899_695
print("The hexadecimal number 0x1234567890ABCDEF has decimal representation", 0x1234_5678_90AB_CDEF)

# converting an integer to its string representation in a given base
print("bin() for binary:", bin(value))
print("oct() for octal:", oct(value))
print("hex() for hexadecimal:", hex(value))
