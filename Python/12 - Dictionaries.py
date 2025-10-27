"""
    A dictionary is an unordered set of key: value pairs.

    Notice that:
        A dictionary begins and ends with curly braces { and }.
        Each item consists of a key ("avocado toast") and a value (6).
        Each key: value pair is separated by a comma.
        Key value can't be a list type. Key data type has to be unmutable. It can not change.
        .update() method, If we wanted to add multiple key : value pairs to a dictionary at once, we can use the .update() method.
        zip() Remember that zip() combines two lists into an iterator of tuples with the list elements paired together.
        dict() create a dict from two list dict(zip(keys, values))

"""
my_empty_dictionary = {}

sensors =  {"living room": 21, "kitchen": 23, "bedroom": 20, "pantry": 22}
num_cameras = {"backyard": 6,  "garage": 2, "driveway": 1}

print(sensors)
print(num_cameras)


translations ={ "mountain": "orod", "bread": "bass", "friend": "mellon", "horse": "roch"}
print(translations)


# Add A Key
animals_in_zoo = {}

animals_in_zoo["zebras"] = 8
animals_in_zoo["monkeys"] = 12
animals_in_zoo["dinosaurs"] = 0

print(animals_in_zoo)



# Add Multiple Keys with .update() method
user_ids = {"teraCoder": 9018293, "proProgrammer": 119238}

user_ids.update({"theLooper": 138475, "stringQueen": 85739})

print(user_ids)


''''''''''''''''''''''''''''''
# Overwrite Values
oscar_winners = {"Best Picture": "La La Land", "Best Actor": "Casey Affleck", "Best Actress": "Emma Stone", "Animated Feature": "Zootopia"}


oscar_winners["Supporting Actress"] = "Viola Davis" # Add a key


oscar_winners["Best Picture"] = "Moonlight" # Overwrite a value

print(oscar_winners)


""""""""""""""""""""""""""""""""""""
# Create dict from two list
# key:list1 , value: list2

#Dict Comprehensions 

drinks = ["espresso", "chai", "decaf", "drip"]
caffeine = [64, 40, 0, 120]
zipped_drinks = zip(drinks, caffeine)

drinks_to_caffeine = {key:value for key, value in zipped_drinks}
print(drinks_to_caffeine)



# Create dictionary from two list with dict()
drinks_to_caffeine_2 = dict(zip(drinks, caffeine))
print(drinks_to_caffeine_2)


# Create dictionary using a loop
drinks_to_caffeine_4 = {}
for key in drinks:
  for value in caffeine:
    drinks_to_caffeine_4[key] = value
    
    # I don't get how this code works
    caffeine.remove(value)
    break

print(drinks_to_caffeine_4)




"""______Review________"""

songs = ["Like a Rolling Stone", "Satisfaction", "Imagine", "What's Going On", "Respect", "Good Vibrations"]
playcounts = [78, 29, 44, 21, 89, 5]

plays = {key:value for key, value in zip(songs, playcounts)}

# Options #2 using dict()
plays2 = dict(zip(songs, playcounts))

print(plays)
# print(plays2)

# Add a new key:value
plays["Purple Haze"] = 1

# Overwrite a key:value
plays["Respect"] = 94

# Create a new dict with a dict(plays) as value and a empty dict as another value
library = {"The Best Songs": plays, "Sunday Feelings":{}}

print(library)