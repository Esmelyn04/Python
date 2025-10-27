"""
Review:

How to write a for loop.
How to use range in a loop.
How to write a while loop.
What infinite loops are and how to avoid them.
How to control loops using break and continue..
How to write elegant loops as list comprehensions.
"""

# number 1-9 (inclusive) using range()
single_digits = range(10)
squares = []

# Loop to print out each digits
for digits in single_digits:
  print(digits)
  # add to list squares each digit to the 2nd power using append()
  squares.append(digits ** 2)
print(squares)

# create cube list and add each digit to the 3rd power using list comprehension
cubes = [ digit ** 3 for digit in single_digits]
print(cubes)
