class Dog:
  #class variables
  sound = "Woof"

  #class init constructor
  def __init__(self, name, age):
    self.name = name
    self.age = age

  #class method
  def bark(self):
    print(Dog.sound)


''''''''''''''''''''''''''''''

# Write your code below
class Employee():
  #class variables
  new_id = 1

  #class init constructor
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  #class method
  def say_id(self):
    print("My id is {}.".format(self.id))
    print(f"My id is {self.id}.")
    print("My id is", self.id)
    print("\n")


#class instance, object
e1 = Employee()
e2 = Employee()
#call a class method from a object
e1.say_id()
e2.say_id()

"""

   ############## OOP Pillar: Inheritance #########################

"""

class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  def say_id(self):
    print("My id is {}.".format(self.id))

# Write your code below

# class Admin inherits from class Employee
class Admin(Employee):
  pass


e1 = Employee()
e2 = Employee()

e3 = Admin()
e3.say_id()

''''''''''''''''''''''''''''''''''''''
"""
    Overriding Methods
"""
class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  def say_id(self):
    print("My id is {}.".format(self.id))

class Admin(Employee):
  # Write your code below

  # Override method say_id() from the Employee class
  def say_id(self):
    print("I am an Admin")
  

e1 = Employee()
e2 = Employee()
e3 = Admin()
e3.say_id()
#prints => I am an Admin

# We can print a object variable self.id
print(e3.id)
#prints => 3

''''''''''''''''''''''''''''''''''''''
"""
    Overriding Methods
    super() 
    - override parent method with super()
    - When overriding methods we sometimes want to still access the behavior of the parent method.

"""

class Animal:
  def __init__(self, name, sound="Grrrr"):
    self.name = name
    self.sound = sound

  def make_noise(self):
    print("{} says, {}".format(self.name, self.sound))

class Cat(Animal):
  def __init__(self, name):

    # override parent method with super()
    super().__init__(name, sound="Meow!") 

pet_cat = Cat("Rachel")
pet_cat.make_noise() # Rachel says, Meow!

''''''''''''''''''''''''''''''''''''''
class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  def say_id(self):
    print("My id is {}.".format(self.id))

class Admin(Employee):
  def say_id(self):
    # Write your code below:

    # override parent method with super()
    super().say_id()
    # super() keeps the parents method behavior and let's us add extra codes
    print("I am an admin.")

e1 = Employee()
e2 = Employee()
e3 = Admin()
e3.say_id()

''''''''''''''''''''''''''''''''''''''
"""
    Multiple Inheritance: Part 1

    - One form of multiple inheritance is when there are multiple levels of inheritance.
    - This means a class inherits members from its superclass and its super-superclass.

    - super-superclass
    - super-class
    - class

    - Grand Parent
    - Parent
    - Child

"""

class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  def say_id(self):
    print("My id is {}.".format(self.id))

class Admin(Employee):
  def say_id(self):
    super().say_id()
    print("I am an admin.")

# Write your code below
# child class of parent(Admin) and grandparent(Employee)
class Manager(Admin):
  
  def say_id(self):
    print("I am in charge!") #override method
    super().say_id() # super() to keep method behavior after override
    
e1 = Employee()
e2 = Employee()
e3 = Admin()

e4 = Manager()
e4.say_id()

print("\n")


''''''''''''''''''''''''''''''''''''''
"""
    Multiple Inheritance: Part 2

    Another form of multiple inhertance involves a subclass that inherits directly 
    from two classes and can use the attributes and methods of both.


    - Grand Parent
    - Parent1, Parent2
    -      Child

"""
class Animal:
  def __init__(self, name):
    self.name = name

class Dog(Animal):
  def action(self):
    print("{} wags tail. Awwww".format(self.name))

class Wolf(Animal):
  def action(self):
    print("{} bites. OUCH!".format(self.name))

class Hybrid(Dog, Wolf):
  def action(self):
    super().action() # This call Dog.action(self) automatically bc Dog is listed first in the class definition.
    Dog.action(self) # Not necesary to add this code, this is calling action() a second time
    Wolf.action(self)

my_pet = Hybrid("Fluffy")
my_pet.action() # Fluffy wags tail. Awwww
                # Fluffy bites. OUCH!
print('\n')

''''''''''''''''''''''''''''''''''''
class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  def say_id(self):
    print("My id is {}.".format(self.id))

class User:
  def __init__(self, username, role="Customer"):
    self.username = username
    self.role = role

  def say_user_info(self):
    print("My username is {}".format(self.username))
    print("My role is {}".format(self.role))

# Write your code below
class Admin(Employee, User): # Inherits from two parents
  def __init__(self):
    super().__init__()
    User.__init__(self, self.id, "Admin") # override __init__ from User(parent2) class

  def say_id(self):
    super().say_id()
    print("I am an admin.")

e1 = Employee()
e2 = Employee()
e3 = Admin()
e3.say_user_info()
print("\n")

''''''''''''''''''''''''''''''''''''
"""

   ############## OOP Pillar: Polymorphism #########################

    - computer programming, polymorphism is the ability to apply 
      an identical operation onto different types of objects.

"""

class Animal:
  def __init__(self, name):
    self.name = name

  def make_noise(self): # create method
    print("{} says, Grrrr".format(self.name))

class Cat(Animal):

  def make_noise(self): # override parent's method
    print("{} says, Meow!".format(self.name))

class Robot:
  
  def make_noise(self): # create method independent from Animal and Cat classes
    print("beep.boop...BEEEEP!!!")

an_animal = Animal("Bear")
my_pet = Cat("Maisy")
my_vacuum = Robot()

objects = [an_animal, my_pet, my_vacuum]

for object in objects: # calling make_noise() method in each objects has a different output
  object.make_noise()
print('\n')

''''''''''''''''''''''''''''''''''''''''''
class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

  def say_id(self):
    print("My id is {}.".format(self.id))

class Admin(Employee):
  def say_id(self):
    super().say_id()
    print("I am an admin.")

class Manager(Admin):
  def say_id(self):
    super().say_id()
    print("I am in charge!")

# Write your code below
meeting = [Employee(), Admin(), Manager()]
for member in meeting: # calling make_noise() method in each objects has a different output
  member.say_id()
  print("\n")

''''''''''''''''''''''''''''''''''''''''''''
"""
  ######## Dunder Methods ##########

  __init__()
  __repr__()
  __add__()

"""
class Animal:
  def __init__(self, name):
    self.name = name

  def __repr__(self):
    return self.name

  def __add__(self, another_animal):
    return Animal(self.name + another_animal.name)

a1 = Animal("Horse")
a2 = Animal("Penguin")
a3 = a1 + a2
print(a1) # Prints "Horse"
print(a2) # Prints "Penguin"
print(a3) # Prints "HorsePenguin"

print("\n")
''''''''''''''''''''''''''''''
class Employee():
  new_id = 1
  def __init__(self):
    self.id = Employee.new_id
    Employee.new_id += 1

class Meeting:
  def __init__(self):
    self.attendees = []
  
  def __add__(self, employee):
    print("ID {} added.".format(employee.id))
    self.attendees.append(employee)

  # Write your code
  def __len__(self):
    return len(self.attendees)
    
e1 = Employee()
e2 = Employee()
e3 = Employee()
m1 = Meeting()
m1 + e1
m1 + e2
m1 + e3
print(len(m1))

''''''''''''''''''''''''''''''''''''
"""

   ############## OOP Pillar: Abstraction #########################

    - Abstraction helps with the design of code by defining 
      necessary behaviors to be implemented within a class structure

    - By doing so, abstraction also helps avoid leaving out or overlapping class 
      functionality as class hierarchies get larger

"""
print("\n")
from abc import ABC, abstractmethod

class Animal(ABC):
  def __init__(self, name):
    self.name = name

  @abstractmethod   # The Classes that inherited from Animal has to implement this method 
  def make_noise(self):
    pass

class Cat(Animal):
  def make_noise(self): # Abstract method implementation 
    print("{} says, Meow!".format(self.name))

class Dog(Animal):
  def make_noise(self): # Abstract method implementation 
    print("{} says, Woof!".format(self.name))

kitty = Cat("Maisy")
doggy = Dog("Amber")
kitty.make_noise() # "Maisy says, Meow!"
doggy.make_noise() # "Amber says, Woof!"

''''''''''''''''''''''''''''''''
print("\n")
from abc import ABC, abstractmethod

class AbstractEmployee(ABC):
  new_id = 1
  def __init__(self):
    self.id = AbstractEmployee.new_id
    AbstractEmployee.new_id += 1

  @abstractmethod
  def say_id(self):
    pass

# Write your code below
class Employee(AbstractEmployee):
    def say_id(self):
      return self.id

e1 = Employee()
e1.say_id()
print(e1.say_id())
print("\n")
''''''''''''''''''''''''''''''''''''
"""

   ############## OOP Pillar: Encapsulation #########################

    - Encapsulation is the process of making methods and data hidden inside the object they relate to. 
      Languages accomplish this with what are called access modifiers like:

      - Public
      - Protected
      - Private


      - Protected (self._id) 
        there is a common convention amongst developers to use a single underscore self._x to indicate that a member is protected. 

      - Private (self.__id)
        we can declare a member as private with two leading underscores self.__x. 
        This is more than just a convention in Python because of a mechanism called name mangling. 
        Members that are preceded with two underscores have their names modified in the background to obj._Classname__x. 

"""


class Employee():
    def __init__(self):
        self._id = "Protected"
        self.__id = "Private"
        # Write your code below
        

e = Employee()
print(dir(e)) # print '_Employee__id' first "Private"
              # print '_id' last "Protected"
print("\n")
"""
  Getters, Setters and Deleters

  Using getter, setter, and deleter functions are one way to implement encapsulation 
  within Python where the state of class attributes can be handled within the class.

  These functions are useful in making sure that the data being handled is appropriate 
  for the defined class functionality.
"""

class Animal:
  def __init__(self, name):
    self._name = name
    self._age = None

  def get_age(self):
    return self._age

  def set_age(self, new_age):
    if isinstance(new_age, int): # Logic to evaluate new_age is a int
      self._age = new_age
    else:
      raise TypeError

  def delete_age(self):
    print("_age Deleted")
    del self._age

a = Animal("Rufus")
print(a.get_age()) # None

a.set_age(10)
print(a.get_age()) # 10

#a.set_age("Ten") # Raises a TypeError
                  # b/c "Ten" is a Str not a Int

a.delete_age() # "_age Deleted"
#print(a.get_age()) # Raises a AttributeError
                    # An AttributeError occurs with a.get_age() after the attribute was deleted.

''''''''''''''''''''''''''''''
print("\n")
class Employee():
  new_id = 1
  def __init__(self, name=None):
    self.id = Employee.new_id
    Employee.new_id += 1
    self._name = name

  # Write your code below
  def get_name(self):
    return self._name

  def set_name(self, new_name):
    self._name = new_name

  def del_name(self):
    del self._name


e1 = Employee("Maisy")
e2 = Employee()

print(e1.get_name())

e2.set_name("Fluffy")
print(e2.get_name())

e2.del_name()
# print(e2.get_name()) # AttributeError: 'Employee' object has no attribute '_name'