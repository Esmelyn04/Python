
"""
The zip() function takes two (or more) lists as inputs and returns an object 
that contains a list of pairs. Each pair contains one element from each of the inputs. 
This is how we would do it for our owners and dogs_names lists:
"""
owners = ["Jenny", "Alexus", "Sam", "Grace"]
dogs_names = ["Elphonse", "Dr. Doggy DDS", "Carter", "Ralph"]

#zip() return the memory location of the two list
names_and_dogs_names =zip(owners,dogs_names)

#This print location in computer memory location a zip object
print(names_and_dogs_names)

#covert using list but the result is a tuple object no a list object
list_of_names_and_dogs_names = list(names_and_dogs_names)
print(list_of_names_and_dogs_names)