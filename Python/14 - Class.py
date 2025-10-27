"""
    INTRODUCTION TO CLASSES 
"""

"""
    Types
"""
print("############ Types of data ############")

a_string = "Cool String"
an_int = 12

print(type(a_string))
# prints "<class 'str'>"

print(type(an_int))
# prints "<class 'int'>"

print(type(5))

my_dict = {}
print(type(my_dict))

my_list = []
print(type(my_list))


"""
    Class
"""

# Empty Class
class CoolClass:
  pass


# Create a instance of the Class
class Facade:
  pass

facade_1 = Facade()

# Object-Oriented Programming OOP
print("############ Types of a Class ############")

facade_1_type = type(facade_1)
print(facade_1_type)

# Class Variables
class Musician:
  title = "Rockstar"

drummer = Musician()
print(drummer.title)
# prints "Rockstar"

class Grade:
  minimum_passing = 65


"""
    Methods
        - Methods are functions that are defined as part of a class.
        - (self) The first argument in a method is always the object that is calling the method. 
"""
print("############ Class Methods ############")

class Dog:
  dog_time_dilation = 7

  def time_explanation(self):
    print("Dogs experience {} years for every 1 human year.".format(self.dog_time_dilation))

pipi_pitbull = Dog()
pipi_pitbull.time_explanation()
# Prints "Dogs experience 7 years for every 1 human year."

print("\n")
print("############ Class Methods With Arguments ############")

class DistanceConverter:
  kms_in_a_mile = 1.609
  def how_many_kms(self, miles):
    return miles * self.kms_in_a_mile

converter = DistanceConverter()
kms_in_5_miles = converter.how_many_kms(5)
print(kms_in_5_miles)
print("\n")

""""""""""""""""""""""""""""""""""""""
# class to calculate the Area of a circle

class Circle:
  pi = 3.14

  def area(self, radius):
    return self.pi * radius**2

circle = Circle()

pizza_area = circle.area(12/2)
print(pizza_area)

teaching_table_area = circle.area(36/2)
print(teaching_table_area)

round_room_area = circle.area(11460/2)
print(round_room_area)
print("\n")


print("############ Class Constructors ############")
"""
    Methods that are used to prepare an object being instantiated are called constructors.

   __init__() method 
                    This method is used to initialize a newly created object. 
                    It is called every time the class is instantiated (create a instance of the class)

"""

class Shouter:
  def __init__(self):
    print("HELLO?!")

shout1 = Shouter()
# prints "HELLO?!"

shout2 = Shouter()
# prints "HELLO?!"


''''''''''''''''''''''''''
class Shouter:
  def __init__(self, phrase):
    # make sure phrase is a string
    if type(phrase) == str:

      # then shout it out
      print(phrase.upper())

shout1 = Shouter("shout")
# prints "SHOUT"

shout2 = Shouter("shout")
# prints "SHOUT"

shout3 = Shouter("let it all out")
# prints "LET IT ALL OUT"

''''''''''''''''''''''''''''''''
class Circle:
  pi = 3.14
  
  # Add constructor here:
  def __init__(self, diameter):
    print(f"New circle with diameter: {diameter}")

teaching_table = Circle(36)
# prints "New circle with diameter: 36"


print("\n############ Instance Variable ############")
"""
  The data held by an object is referred to as an instance variable.
"""

class FakeDict:
  pass

# Instance two Object
fake_dict1 = FakeDict()
fake_dict2 = FakeDict()

# Assinged Instance Variable to each object
fake_dict1.fake_key = "This works!"
fake_dict2.fake_key = "This too!"

# Let's join the two strings together!
working_string = "{} {}".format(fake_dict1.fake_key, fake_dict2.fake_key)
print(working_string)
# prints "This works! This too!"

''''''''''''''''''''''''''
class Store:
  pass

alternative_rocks = Store()
isabelles_ices = Store()

alternative_rocks.store_name = "Alternative Rocks"
isabelles_ices.store_name = "Isabelle's Ices"

# print #1
print(alternative_rocks.store_name)
print(isabelles_ices.store_name)
# print #2
print(alternative_rocks.store_name, isabelles_ices.store_name)
# print #3 .format
print("{} {}".format(alternative_rocks.store_name, isabelles_ices.store_name))
# print #4 using f
print(f"{alternative_rocks.store_name} {isabelles_ices.store_name}")


print("\n############ Instance Variable ############")
"""
  Attribute Functions

  hassttr()
    hasattr(object, “attribute”) has two parameters:
    will return True if an object has a given attribute and False otherwise.


  getattr()
    getattr(object, “attribute”, default) has three parameters (one of which is optional):
    will return the value of a given object and attribute. In this function, 
    we can also supply a third argument that will be the default 
    if the object does not have the given attribute.

"""
class NoCustomAttributes:
  pass

attributeless = NoCustomAttributes()

try:
  attributeless.fake_attribute
except AttributeError:
  print("This text gets printed!")

# prints "This text gets printed!"

hasattr(attributeless, "fake_attribute")
# returns False

getattr(attributeless, "other_fake_attribute", 800)
# returns 800, the default value


''''''''''''''''''''''''''
can_we_count_it = [
  {'s': False}, 
  "sassafrass", 
  18, 
  ["a", "c", "s", "d", "s"]
  ]

for element in can_we_count_it:
  if hasattr(element, "count"):
    print(str(type(element)) + " has the count attribute!")

  else:
    print(str(type(element)) + " does not have the count attribute :(")



print("\n############ Self ############")
"""
  Self
    self keyword refers to the object and not the class being called
"""

class SearchEngineEntry:
  secure_prefix = "https://"
  def __init__(self, url):
    self.url = url

  def secure(self):
    return "{prefix}{site}".format(prefix=self.secure_prefix, site=self.url)

codecademy = SearchEngineEntry("www.codecademy.com")
wikipedia = SearchEngineEntry("www.wikipedia.org")

print(codecademy.secure())
# prints "https://www.codecademy.com"

print(wikipedia.secure())
# prints "https://www.wikipedia.org"
''''''''''''''''''''''''''''''''''''''''''''''''
class Circle:
  pi = 3.14
  def __init__(self, diameter):
    print("Creating circle with diameter {d}".format(d=diameter))
    # Add assignment for self.radius here:
    self.radius = diameter/2

  def circumference(self):
    return 2 * self.pi * self.radius

medium_pizza = Circle(12)
teaching_table = Circle(36)
round_room = Circle(11460)

print(medium_pizza.circumference())
print(teaching_table.circumference())
print(round_room.circumference())

print("\n############ dic() object's attributes ############")
"""
  Everything is an Object

    dir()
    We can use the dir() function to investigate an object's attributes at runtime.
    dir() is short for directory and offers an organized presentation of object attributes.
"""

class FakeDict:
  pass

fake_dict = FakeDict()
fake_dict.attribute = "Cool"

print("\n")
print(dir(fake_dict))
# Prints ['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', 
# '__format__', '__ge__', '__getattribute__', '__gt__', '__hash__', '__init__()', 
# '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__',
# '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 
# '__weakref__', 'attribute']

''''''''''''''''''''''''''
fun_list = [10, "string", {'abc': True}]

type(fun_list)
# Prints <class 'list'>

print("\n")
print(dir(fun_list))
# Prints ['__add__', '__class__', [...], 'append', 'clear', 'copy', 
# 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']

''''''''''''''''''''''''''''''
print("\n")
print(dir(5))

def this_function_is_an_object(num):
  return num

print("\n")
print(dir(this_function_is_an_object))

print("\n############ String Representation __repr__() ############")
"""
  __repr__()
    -This is a method we can use to tell Python what we want the string representation of the class to be.
    __repr__() can only have one parameter, self, and must return a string.
    __repr__() method change the default return string representation when we use print() function on a object.
"""

class Employee():
  def __init__(self, name):
    self.name = name
    print("From the constructor __init__" , name)

  def __repr__(self):
    return "From the constructor __repr__ {}".format(self.name)

argus = Employee("Argus Filch")
print(argus)
print("\n")
# prints "Argus Filch"

''''''''''''''''''''''''''''''''''''''''''
class Circle:
  pi = 3.14
  
  def __init__(self, diameter):
    self.radius = diameter / 2

  def __repr__(self):
    return "Circle with radius {radius}".format(radius=self.radius)
  
  def area(self):
    return self.pi * self.radius ** 2
  
  def circumference(self):
    return self.pi * 2 * self.radius
  
  
medium_pizza = Circle(12)
teaching_table = Circle(36)
round_room = Circle(11460)

print(medium_pizza)
print(teaching_table)
print(round_room)

''''''''''''''''''''''''''''''''''''
print("\n############ Class Review ############")

class Student:
  def __init__(self, name, year):
    self.name = name
    self.year = year
    self.grades = []

  def add_grade(self, grade):
    if type(grade) is Grade:
      self.grades.append(grade)

class Grade:
  minimum_passing = 65

  def __init__(self, score):
    self.score = score

  # return grade score when Student.grades is called
  # ex: print(pieter.grades)
  def __repr__(self):
    return str(self.score)
    # return f"score:{self.score}"
    # return "score:{}".format(self.score)
  

roger = Student("Roger van der Weyden", 10)
sandro = Student("Sandro Botticelli", 12)  
pieter = Student("Pieter Bruegel the Elder", 8)

pieter.add_grade(Grade(100))
print(pieter.grades)

