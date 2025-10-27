
"""
datetime helps you work with dates and times in Python.
"""
# Import datetime from datetime below:
from datetime import datetime

current_time = datetime.now()

print(current_time)

''''''''''''''''''''''''''''''''''''''
# Import random below:
import random

"""
random.choice() which takes a list as an argument and returns a number from the list
random.randint() which takes two numbers as arguments and generates a random number between the two numbers you passed in
"""

# Create random_list below:
random_list = [random.randint(1,100) for number in range(101)]

# Create randomer_number below:
randomer_number = random.choice(random_list)

# Print randomer_number below:
print(randomer_number)

random_list_2 = []
for num in range(101):
  random_list_2.append(random.randint(1,100))
  # print(num)
print(random_list_2)


''''''''''''''''''''''''''''''''''''''''''

# Import Decimal below:
from decimal import Decimal

# Fix the floating point math below:
two_decimal_points = Decimal('0.2') + Decimal('0.69')
print(two_decimal_points)

four_decimal_points = Decimal('0.53') * Decimal('0.65')
print(four_decimal_points)

''''''''''''''''''''''''''''''''''''
# Import library below:
from library import always_three


# Call your function below:
print(always_three())