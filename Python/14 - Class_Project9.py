class Business:
  def __init__(self, name, franchises):
    self.name = name
    self.franchises = franchises


class Franchise:
  def __init__(self, address, menus):
    self.address = address
    self.menus = menus

  # String Representation
  def __repr__(self):
    return "Store address: " + self.address

  def available_menus(self, time):
    available_menus = []
    for menu in self.menus:
      if time >= menu.start_time and time <= menu.end_time:
        available_menus.append(menu)
    return available_menus


class Menu:
  # Constructor initialize objects __init__
  def __init__(self, name, items, start_time, end_time):
    self.name = name
    self.items = items
    self.start_time = start_time
    self.end_time = end_time

  # Constructor String Representation __repr__
  def __repr__(self):
    return (f"{self.name} menu available from {self.start_time} to {self.end_time}")

  # Class Method
  def calculate_bill(self, purchased_items):
    total_price = 0
    for item in purchased_items:
      if item in self.items:
        total_price += self.items[item]
    return f"Total order price: ${total_price}"


# Brunch Menu served from 11am to 4pm
brunch_items = {
  'pancakes': 7.50, 'waffles': 9.00, 'burger': 11.00, 'home fries': 4.50, 'coffee': 1.50, 'espresso': 3.00, 'tea': 1.00, 'mimosa': 10.50, 'orange juice': 3.50
  }

# Menu class instance
brunch = Menu("Brunch", brunch_items, 1100, 1600)

# Early_bird Menu served from 3pm to 6pm
early_bird_items = {
  'salumeria plate': 8.00, 'salad and breadsticks (serves 2, no refills)': 14.00, 'pizza with quattro formaggi': 9.00, 'duck ragu': 17.50, 'mushroom ravioli (vegan)': 13.50, 'coffee': 1.50, 'espresso': 3.00
}

# Menu class instance
early_bird = Menu("Early_bird", early_bird_items, 1500, 1800)

# Dinner Menu server from 5pm to 11pm
dinner_items = {
  'crostini with eggplant caponata': 13.00, 'caesar salad': 16.00, 'pizza with quattro formaggi': 11.00, 'duck ragu': 19.50, 'mushroom ravioli (vegan)': 13.50, 'coffee': 2.00, 'espresso': 3.00
  }

# Menu class instance
dinner = Menu("Dinner", dinner_items, 1700, 2300)


# Kids Menu server from 11am to 9pm
kids_items = {
  'chicken nuggets': 6.50, 'fusilli with wild mushrooms': 12.00, 'apple juice': 3.00
  }
# Menu class instance
kids = Menu("Kids", kids_items, 1100, 2100)

#Menu list
menus = [brunch, early_bird, dinner, kids]

# Try String Representation of object 
print(brunch)

# Calculate a total order price
print(brunch.calculate_bill(['pancakes', 'home fries', 'coffee']))

# Calculate a total order price
print(early_bird.calculate_bill(['salumeria plate', 'mushroom ravioli (vegan)']))

# Franchise class instance
flagship_store = Franchise(
  "1232 West End Road", menus
)

# Franchise class instance
new_installment = Franchise(
  "12 East Mulberry Street", menus
)


# Franchise String Representation
print(flagship_store)
print(new_installment)


# Try our available_menus method
print(flagship_store.available_menus(1200))
print(new_installment.available_menus(1700))

# Business Class Instance
basta = Business(
  "Basta Fazoolin' with my Heart",
  [flagship_store, new_installment]
 )

# Arepa 
"""
Create:
  1. Menu
  2. Franchise
  3. Business
"""
# Arepa Menu server from 10am to 8pm
arepas_items = {
  'arepa pabellon': 7.00, 'pernil arepa': 8.50, 'guayanes arepa': 8.00, 'jamon arepa': 7.50
  }

arepas_menu = Menu(
  "Take a' Arepa", arepas_items, 1000, 2000
  )

arepas_place = Franchise(
  "189 Fitzgerald Avenue", arepas_menu
)

arepa = Business(
  "Take a' Arepa",
  [arepas_place]
 )

print(arepa.name, arepa.franchises)

















