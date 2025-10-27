
inventory = ["twin bed", "twin bed", "headboard", "queen bed", 
             "king bed","dresser", "dresser", "table", "table", 
             "nightstand", "nightstand", "king bed", "king bed", 
             "twin bed", "twin bed", "sheets", "sheets", 
             "pillow", "pillow"]

#len()
inventory_len = len(inventory)
print(inventory_len)

#Slice first element
first = inventory[0]
print(first)

#Slice last element
last = inventory[-1]
print(last)

#Slice start:end element 2 to 6
inventory_2_6 = inventory[2:6]
print(inventory_2_6)

#Slice first 3 element
first_3 = inventory[:3]
print(first_3)

#count() number of "twin bed"
twin_beds = inventory.count("twin bed")
print(twin_beds)

#pop() remove 5th item in list (index #4)
removed_item = inventory.pop(4)
print(removed_item)

#insert(index, item) add item as the 11th element
inventory.insert(10, "19th Century Bed Frame")
print(inventory)

#sort() order the original list in alphabetic order
inventory.sort()
print(inventory)
#sorted() return a copy list in alphabetic order
inventory_sorted = sorted(inventory)
print(inventory_sorted)

"""
WORKING WITH LISTS IN PYTHON
In this lesson, we learned how to:

insert()
Add elements to a list by index using the .insert() method.

pop()
Remove elements from a list by index using the .pop() method.

range()
Generate a list using the range() function.

len()
Get the length of a list using the len() function.

sliceing [:]
Select portions of a list using slicing syntax.

count()
Count the number of times that an element appears in a list using the .count() method.

sort() & sorted()
Sort a list of items using either the .sort() method or sorted() function.
"""