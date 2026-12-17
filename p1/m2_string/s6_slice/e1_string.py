"""
Python Course - Part 1

https://github.com/egalli64/pyco

Module 2 - String

Sequences - slice on string
"""
a_string = "slartibartfast"
print(f"A string: '{a_string}'\n")

# start and stop: -lar--...
print(f"Plain slice [1..4): '{a_string[1:4]}'")

# implicit start: sla--
print(f"Implicit start [0..3): '{a_string[:3]}'")

# implicit stop: ---rti...
print(f"Implicit stop [3..len(a_string)]: '{a_string[3:]}'")

# negative start with implicit stop: ...--ast
print(f"Negative start, implicit stop: [-3..len(a_string)] '{a_string[-3:]}'")

# negative step reverses the string: tsaf...
print(f"Reverse with step -1: '{a_string[::-1]}'")

# step 2, starting from 0: s-a-t-...
print(f"Every second character from index 0: '{a_string[::2]}'")

# step 2, starting from 1: -l-r-i...
print(f"Every second character from index 1: '{a_string[1::2]}'")

# No exception on slicing
print(f"Bad interval leads to an empty slice: '{a_string[42:18]}'")
