
#Review Built-in containers

# List
# Lists are an ordered group of elements. Elements can be added, removed, accessed, and modified.

products = ['t-shirt', 'pants', 'shoes', 'dress', 'blouse']

products.append('jacket')
products.sort()
products.remove('shoes')

# Turples
# Tuples are immutable objects which group multiple elements together. They are similar to lists, except that they cannot be modified once created.

searched_terms = ('clothes', 'phone', 'app', 'purchase', 'clothes', 'store', 'app', 'clothes')

term = searched_terms[2]
num_of_occurrences = searched_terms.count('clothes')

# Dictionaries
# Dictionaries are unordered groups of key-value pairs.

orders = {'order_4829': {'type': 't-shirt', 'size': 'large', 'price': 9.99}, 
          'order_6184': {'type': 'pants', 'size': 'medium', 'price': 14.99}
         }

order_4829_price = orders['order_4829']['price']
order_6184_size = orders['order_6184']['size']
orders['order_4829']['size'] = 'x-large'
num_of_orders = len(orders)

# Sets
# Sets are unordered groups of elements that cannot contain duplicates, elements cannot be modified.

old_products_set = {'t-shirt', 'pants', 'shoes'}
new_products_set = {'t-shirt', 'pants', 'blouse', 'dress'}
updated_products = new_products_set | old_products_set
removed_products = old_products_set - new_products_set

''''''''''''
# Write your code below!

# Checkpount #1
company_name = 'Python Powered Patterned Products'

# Checkpoint #2
company_location = (25.389907, -90.125014)

# Checkpoint #3
company_products = ['shoes', 'shirts', 'pants', 'jackets', 'dresses']

# Checkpoint #4
company_data = {'name': company_name, 'location': company_location, 'products': company_products}



''''''''''''''''''''''''''''''''''''

"""
        Introduction to Specialized Containers

"""

from collections import OrderedDict
 
orders = OrderedDict({'order_4829': {'type': 't-shirt', 'size': 'large', 'price': 9.99},
          'order_6184': {'type': 'pants', 'size': 'medium', 'price': 14.99},
          'order_2905': {'type': 'shoes', 'size': 12, 'price': 22.50}})
 
orders.move_to_end('order_4829')
orders.popitem()
print(orders)
# Output => OrderedDict([('order_6184', {'type': 'pants', 'size': 'medium', 'price': 14.99}), ('order_2905', {'type': 'shoes', 'size': 12, 'price': 22.5})])

"""
    Deque

    - These are similar to lists, but they are optimized for appending and popping to the front and back, rather than having optimized accessing. 
"""



"""
    Named Tuple

        - Tuples, another common built-in container, are very useful for grouping together data that does not need to be modified in the future. 
"""

from collections import namedtuple
clothes = [('t-shirt', 'green', 'large', 9.99),
           ('jeans', 'blue', 'medium', 14.99),
           ('jacket', 'black', 'x-large', 19.99),
           ('t-shirt', 'grey', 'small', 8.99),
           ('shoes', 'white', '12', 24.99),
           ('t-shirt', 'grey', 'small', 8.99)]

# Write your code below!

# Checkpoint #1
ClothingItem = namedtuple('ClothingItem', ['type', 'color', 'size', 'price'])

# Checkpoint #2
new_coat = ClothingItem('coat', 'black', 'small', 14.99)

# Checkpoint #3
coat_cost = new_coat.price

# Checkpoint #4
updated_clothes_data = []
for elem in clothes:
  updated_clothes_data.append(ClothingItem(elem[0], elem[1], elem[2], elem[3]))

print(updated_clothes_data)

# Output =>
# [ClothingItem(type='t-shirt', color='green', size='large', price=9.99), 
# ClothingItem(type='jeans', color='blue', size='medium', price=14.99), 
# ClothingItem(type='jacket', color='black', size='x-large', price=19.99), 
# ClothingItem(type='t-shirt', color='grey', size='small', price=8.99), 
# ClothingItem(type='shoes', color='white', size='12', price=24.99), 
# ClothingItem(type='t-shirt', color='grey', size='small', price=8.99)]


"""
    DefaultDict

    - When we try to access a key-value pair in a dictionary, but the key does not exist, a dictionary will normally throw a KeyError. 

    - Python offers to deal with this issue is by having a default missing value in the dictionary, and this is exactly what the defaultdict collection does.


"""

from collections import defaultdict

validate_prices = defaultdict(lambda: 'No Price Assigned')

validate_prices['jeans'] = 19.99
validate_prices['shoes'] = 24.99
validate_prices['t-shirt'] = 9.99
validate_prices['blouse'] = 19.99

print(validate_prices['jacket'])
# Output => No Price Assigned

''''''''''''''''''''''''

from collections import defaultdict
site_locations = {'t-shirt': 'Shirts',
                  'dress shirt': 'Shirts',
                  'flannel shirt': 'Shirts',
                  'sweatshirt': 'Shirts',
                  'jeans': 'Pants',
                  'dress pants': 'Pants',
                  'cropped pants': 'Pants',
                  'leggings': 'Pants'
                  }
updated_products = ['draped blouse', 'leggings', 'undershirt', 'dress shirt', 'jeans', 'sun dress', 'flannel shirt', 'cropped pants', 'dress pants', 't-shirt', 'camisole top', 'sweatshirt']

# Write your code below!

# Checkpoint #1
validated_locations = defaultdict(lambda: 'TODO: Add to website')

# Checkpoint #2
validated_locations.update(site_locations)

# Checkpoint #3
for item in updated_products:
    site_locations[item] = validated_locations[item]

print(site_locations)
# Output =>
# {'t-shirt': 'Shirts', 'dress shirt': 'Shirts', 'flannel shirt': 'Shirts', 'sweatshirt': 'Shirts', 
# 'jeans': 'Pants', 'dress pants': 'Pants', 'cropped pants': 'Pants', 'leggings': 'Pants', 
# 'draped blouse': 'TODO: Add to website', 'undershirt': 'TODO: Add to website', 'sun dress': 'TODO: Add to website', 
# 'camisole top': 'TODO: Add to website'}

"""
    OrderedDict

    - The OrderedDict container allows us to access values using keys, but it also preserves the order of the elements inside of it.
"""

from collections import OrderedDict

orders = OrderedDict()

orders.update({'order_2905': {'type': 'shoes', 'size': 12, 'price': 22.50}})
orders.update({'order_6184': {'type': 'pants', 'size': 'medium', 'price': 14.99}})
orders.update({'order_4829': {'type': 't-shirt', 'size': 'large', 'price': 9.99}})

# Get a specific order
find_order = orders['order_2905']
print(find_order)
# Output => {'type': 'shoes', 'size': 12, 'price': 22.5}

# Get the data in a list format
orders_list = list(orders.items())
third_order = orders_list[2]
print(third_order)
# Output => ('order_4829', {'type': 't-shirt', 'size': 'large', 'price': 9.99})

# Move an item to the end of the OrderedDict
orders.move_to_end('order_4829')

# Pop the last item in the dictionary
last_order = orders.popitem()

''''''''''''''''''''''''

from collections import OrderedDict

# The first 15 orders are provided
order_data = [['Order: 1', 'purchased'],
              ['Order: 2', 'purchased'],
              ['Order: 3', 'purchased'],
              ['Order: 4', 'returned'],
              ['Order: 5', 'purchased'],
              ['Order: 6', 'canceled'],
              ['Order: 7', 'returned'],
              ['Order: 8', 'purchased'],
              ['Order: 9', 'returned'],
              ['Order: 10', 'canceled'],
              ['Order: 11', 'purchased'],
              ['Order: 12', 'returned'],
              ['Order: 13', 'purchased'],
              ['Order: 14', 'canceled'],
              ['Order: 15', 'purchased']]

# Write your code below!

# Checkpoint #1
orders = OrderedDict(order_data)

# Checkpoint #2
to_move = []
to_remove = []
for key, val in orders.items():
  if val == 'returned':
    to_move.append(key)
  elif val == 'canceled':
    to_remove.append(key)

# Checkpoint #3
for item in to_remove:
  orders.pop(item)

# Checkpoint #4
for item in to_move:
  orders.move_to_end(item)

# Checkpoint #5
print(orders)
# Output =>
# OrderedDict([('Order: 1', 'purchased'), ('Order: 2', 'purchased'), ('Order: 3', 'purchased'), ('Order: 5', 'purchased'), 
# ('Order: 8', 'purchased'), ('Order: 11', 'purchased'), ('Order: 13', 'purchased'), ('Order: 15', 'purchased'), 
# ('Order: 4', 'returned'), ('Order: 7', 'returned'), ('Order: 9', 'returned'), ('Order: 12', 'returned')])

"""
    ChainMap
"""


"""
    Counter


"""

clothes_list = ['skirt', 'hoodie', 'dress', 'blouse', 'jeans', 'shoes', 'skirt', 'skirt', 'jeans', 'hoodie', 'boots', 
                'jeans', 'jacket', 't-shirt', 'skirt', 'skirt', 'dress', 'shoes', 'blouse', 'hoodie', 'skirt', 'boots', 
                'shoes', 'boots', 'jeans', 'hoodie', 'blouse', 'hoodie', 'shoes', 'shoes', 'blouse', 'boots', 'blouse', 
                'hoodie', 't-shirt', 'jeans', 'dress', 'skirt', 'jacket', 'boots', 'skirt', 'dress', 'jeans', 'jeans', 
                'jacket', 'jeans', 'shoes', 'dress', 'hoodie', 'blouse']

counter_items = {}
for item in clothes_list:
    if item not in counter_items:
       counter_items[item] = 1
    else:
       counter_items[item] += 1

print(counter_items)
# Output =>
# {'skirt': 8, 'hoodie': 7, 'dress': 5, 'blouse': 6, 'jeans': 8, 'shoes': 6, 'boots': 5, 'jacket': 3, 't-shirt': 2}


#  Here is what the same problem looks like, but with the Counter container:
from collections import Counter

counted_items = Counter(clothes_list)
print(counted_items)
# Output => Counter({'skirt': 8, 'jeans': 8, 'hoodie': 7, 'blouse': 6, 'shoes': 6, 'dress': 5, 'boots': 5, 'jacket': 3, 't-shirt': 2})

#This allows us to create a much more elegant solution without many lines of code. 
# Additionally, the Counter class has methods that provide further utility when working with our data.


''''''''''''''''''''''''

from collections import Counter
opening_inventory = ['shoes', 'shoes', 'skirt', 'jeans', 'blouse', 'shoes', 't-shirt', 'dress', 'jeans', 'blouse', 'skirt', 'skirt', 'shorts', 'jeans', 'dress', 't-shirt', 'dress', 'blouse', 't-shirt', 'dress', 'dress', 'dress', 'jeans', 'dress', 'blouse']

closing_inventory = ['shoes', 'skirt', 'jeans', 'blouse', 'dress', 'skirt', 'shorts', 'jeans', 'dress', 'dress', 'jeans', 'dress', 'blouse']

# Write your code below!

# Checkpoint #1
def find_amount_sold(opening, closing, item):

  # Checkpoint #2
  opening_count = Counter(opening)
  closing_count = Counter(closing)

  # Checkpoint #3
  opening_count.subtract(closing_count)

  # Checkpoint #4
  return opening_count[item]

# Checkpoint #5
tshirts_sold = find_amount_sold(opening_inventory, closing_inventory, 't-shirt')
print(tshirts_sold)
# Output => 3

"""
    Container Wrappers

"""

class Customer:
 
  def __init__(self, name, age, address, phone_number):
    self.name = name
    self.age = age
    self.address = address
    self.phone_number = phone_number


class CustomerWrap(Customer):
 
  def __init__(self, name, age, address, phone_number):
    self.customer = Customer(name, age, address, phone_number)
 
  def display_customer_info(self):
    print('Name: ' + self.customer.name)
    print('Age: ' + str(self.customer.age))
    print('Address: ' + self.customer.address)
    print('Phone Number: ' + self.customer.phone_number)


customer = CustomerWrap('Dmitri Buyer', 38, '123 Python Avenue', '5557098603')
customer.display_customer_info()
# Output => 
# Name: Dmitri Buyer
# Age: 38
# Address: 123 Python Avenue
# Phone Number: 5557098603
