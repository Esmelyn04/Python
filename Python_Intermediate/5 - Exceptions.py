"""
  EXCEPTIONS
  Review
  Congratulations, you have now mastered many techniques for interacting with exceptions in Python! We learned:

  How exceptions differ from syntax errors
  How to read tracebacks
  How try/except/else/finally provides us with a powerful control flow for handling exceptions
  How to create and raise custom exceptions to provide more helpful errors to users of our code
  These tools will get you very far as a Python developer!
"""

print(NameError.__bases__)
print(TypeError.__bases__)
print(Exception.__bases__)

"""
    Raising Exceptions
"""

# Checkpoint 1
instrument_catalog = {
    'Marimba': 1999,
    'Kora': 499,
    'Flute': 899
}

def print_instrument_price(instrument):
    # Checkpoint 2
    if instrument in instrument_catalog:
      print('The price of a ' + instrument + ' is ' + str(instrument_catalog[instrument]))
    # Checkpoint 3
    else:
      raise KeyError(instrument + ' is not found in instrument catalog!')

print_instrument_price('Marimba')
print_instrument_price('Flute')
# print_instrument_price('Piano') # Output => KeyError: 'Piano is not found in instrument catalog!'

"""
    Try / Except
"""
print("\n ########## Try/ Except ##########")
colors = {
    'red': '#FF0000',
    'blue': '#0000FF',
    'yellow': '#FFFF00',
}

for color in ('red', 'green', 'yellow'):
  try: 
    print('The hex value of ' + color + ' is ' + colors[color])
  except:
    print('An exception occurred! Color does not exist.')
  print('Loop continues...\n')

''''''''''''''''''''''''''''''
"""
  Catching Specific Exceptions
"""
print("\n ########## Catching Specific Exceptions ##########")

staff = {
  'Austin': {
    'floor managers': 1,
    'sales associates': 5
  },
  'Melbourne': {
    'floor managers': 0,
    'sales associates': 8
  },
  'Beijing': {
    'floor managers': 2,
    'sales associates': 5
  },
}

def print_staff_report(location, staff_dict):

  managers = staff_dict['floor managers']
  sales_people = staff_dict['sales associates']
  ratio = sales_people / managers

  print('Instrument World ' + location + ' has:')
  print(str(sales_people) + ' sales employees')
  print(str(managers) + ' floor managers')
  print('The ratio of sales people to managers is ' + str(ratio))
  print()

for location, staff in staff.items():
  try:
    print_staff_report(location, staff)
  # Checkpoint 1
  except ZeroDivisionError as e:
    print('Could not print sales report for ' + location)
    # Checkpoint 2
    print(e)

"""
  Handling Multiple Exceptions

"""
# try:
#     # Some code to try!
# except NameError:
#     print('We hit a NameError Exception!')
# except KeyError:
#     print('We hit a TypeError Exception!')
# except Exception:
#     print('We hit an exception that is not a NameError or TypeError!')

"""
  The else Clause

"""
print("\n ########## The else Clause ##########")
# try:
#   check_password()

# except ValueError:
#   print('Wrong Password! Try again!')

# else:
#   login_user()
#   # 20 other lines of imaginary code

# Checkpoint 1
customer_rewards = {
  'Zoltan': 82570,
  'Guadalupe': 29850,
  'Mario': 17849
}

def display_rewards_account(customer):
  # Checkpoint 2
  try:
    rewards_number = customer_rewards[customer]
  except KeyError:
    print('Customer was not found in rewards program!')
  # Checkpoint 3
  else:
    print('Rewards account number is: ' + str(rewards_number))

# Checkpoint 4
customer = 'Mario'
display_rewards_account(customer)

"""
  The finally Clause

"""
print("\n ########## The finally Clause ##########")
# try:
#   check_password()

# except ValueError:
#   print('Wrong Password! Try again!')

# else:
#   login_user()
#   # 20 other lines of imaginary code

# finally:
#   load_footer()

''''''''''''''''''
# try:
#     check_password()
# finally:
#     load_footer()
#     # Other code we always want to run 

''''''''''''''''''''''''

import database_Exceptions as database

instrument = 'Kora'
database.connect_to_database()

try:
  database.display_instrument_info(instrument)
except KeyError:
  print('Oh no! This instrument does not exist.')
else:
  print(instrument)
finally:
  database.disconnect_from_database()

"""
  User-defined Exceptions

"""

# class LocationTooFarError(Exception):
#    pass

# def schedule_delivery(distance_from_store):
#     if distance_from_store > 10:
#         raise LocationTooFarError
#     else:
#         print('Scheduling the delivery...')

"""
  Customizing User-defined Exceptions

"""
# def schedule_delivery(distance_from_store):
#     if distance_from_store > 10:
#         raise LocationTooFarError(distance_from_store)
#     else:
#         print('Scheduling the delivery...')

