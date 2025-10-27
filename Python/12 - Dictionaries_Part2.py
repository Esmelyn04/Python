"""
    Get A Key
        Access the values in it by providing the key.

    Get an Invalid Key (KeyError)
        One way to avoid this error is to first check if the key exists in the dictionary:

    Delete a Key
      .pop() to do this. Just like with .get(), 
      we can provide a default value to return if the key does not exist in the dictionary:
      .pop() works to delete items from a dictionary, when you know the key value.


"""







"""
    Get A Key
        Access the values in it by providing the key.
"""

zodiac_elements = {"water": ["Cancer", "Scorpio", "Pisces"], "fire": ["Aries", "Leo", "Sagittarius"], "earth": ["Taurus", "Virgo", "Capricorn"], "air":["Gemini", "Libra", "Aquarius"]}

print(zodiac_elements["earth"])
print(zodiac_elements["fire"])


"""
    Get an Invalid Key (KeyError)
        One way to avoid this error is to first check if the key exists in the dictionary:
"""

zodiac_elements = {"water": ["Cancer", "Scorpio", "Pisces"], "fire": ["Aries", "Leo", "Sagittarius"], "earth": ["Taurus", "Virgo", "Capricorn"], "air":["Gemini", "Libra", "Aquarius"]}

if "energy" in zodiac_elements:
  print(zodiac_elements["energy"])
# return false bc "energy" is not a key in our zodiac_elements dict

# adding "energy" to the dict
zodiac_elements["energy"] = "Not a Zodiac element"

# Run the nested print inside the if...in... again
if "energy" in zodiac_elements:
  print(zodiac_elements["energy"])


"""
  Safely Get a Key
    .get() method to search for a value instead of the my_dict[key] notation we have been using. 
    If the key you are trying to .get() does not exist, it will return None by default:

"""
# Ex: 1
building_heights = {"Burj Khalifa": 828, "Shanghai Tower": 632, "Abraj Al Bait": 601, "Ping An": 599, "Lotte World Tower": 554.5, "One World Trade": 541.3}

#this line will return 632:
building_heights.get("Shanghai Tower")

#this line will return None:
building_heights.get("My House")


# Ex: 2
user_ids = {"teraCoder": 100019, "pythonGuy": 182921, "samTheJavaMaam": 123112, "lyleLoop": 102931, "keysmithKeith": 129384}

# add a default value of 100000 if the user doesn't exist
tc_id = user_ids.get("teraCoder", 100000)
print(tc_id)

# with 100000 as a default value if the user doesn’t exist.
stack_id = user_ids.get("superStackSmash", 100000)
print(stack_id)


''''''''''''''''''''''''''''''''''''''''''''''''
"""
  Delete a Key
    .pop() to do this. Just like with .get(), 
    we can provide a default value to return if the key does not exist in the dictionary:
    .pop() works to delete items from a dictionary, when you know the key value.
"""

raffle = {223842: "Teddy Bear", 872921: "Concert Tickets", 320291: "Gift Basket", 412123: "Necklace", 298787: "Pasta Maker"}
print(raffle)
# Prints {223842: "Teddy Bear", 872921: "Concert Tickets", 412123: "Necklace", 298787: "Pasta Maker"}
print(raffle.pop(100000, "No Prize"))
# Prints "No Prize"
print(raffle)
# Prints {223842: "Teddy Bear", 872921: "Concert Tickets", 412123: "Necklace", 298787: "Pasta Maker"}
print(raffle.pop(872921, "No Prize"))
# Prints "Concert Tickets"
print(raffle)
# Prints {223842: "Teddy Bear", 412123: "Necklace", 298787: "Pasta Maker"}



available_items = {"health potion": 10, "cake of the cure": 5, "green elixir": 20, "strength sandwich": 25, "stamina grains": 15, "power stew": 30}
health_points = 20

health_points += available_items.pop("stamina grains", 0)
health_points += available_items.pop("power stew",0)
health_points += available_items.pop("mystic bread",0)

print(available_items )
print(health_points)


''''''''''''''''''''''''''''''''''''''''''''''''
"""
  Get All Keys
    .keys() method that returns a dict_keys object. A dict_keys object is a view object,
    The dict_keys object returned by .keys() is a set of the keys in the dictionary.
"""

test_scores = {"Grace":[80, 72, 90], "Jeffrey":[88, 68, 81], "Sylvia":[80, 82, 84], "Pedro":[98, 96, 95], "Martin":[78, 80, 78], "Dina":[64, 60, 75]}

print(list(test_scores))
# Prints ["Grace", "Jeffrey", "Sylvia", "Pedro", "Martin", "Dina"]


for student in test_scores.keys():
 print(student)

# Outcome =>
# Grace
# Jeffrey
# Sylvia
# Pedro
# Martin
# Dina

user_ids = {"teraCoder": 100019, "pythonGuy": 182921, "samTheJavaMaam": 123112, "lyleLoop": 102931, "keysmithKeith": 129384}
num_exercises = {"functions": 10, "syntax": 13, "control flow": 15, "loops": 22, "lists": 19, "classes": 18, "dictionaries": 18}

users = user_ids.keys()

lessons = num_exercises.keys()

print(users)

print(lessons)


''''''''''''''''''''''''''''''''''''''''''''''''
"""
  Get All Values
    .values() method that returns a dict_values object 
    (just like a dict_keys object but for values!) with all of the values in the dictionary.

"""

test_scores = {"Grace":[80, 72, 90], "Jeffrey":[88, 68, 81], "Sylvia":[80, 82, 84], "Pedro":[98, 96, 95], "Martin":[78, 80, 78], "Dina":[64, 60, 75]}

for score_list in test_scores.values():
 print(score_list)

# Outcome =>
# [80, 72, 90]
# [88, 68, 81]
# [80, 82, 84]
# [98, 96, 95]
# [78, 80, 78]
# [64, 60, 75]

# get the values as a list object
list(test_scores.values())


num_exercises = {"functions": 10, "syntax": 13, "control flow": 15, "loops": 22, "lists": 19, "classes": 18, "dictionaries": 18}

total_exercises = 0

for num in num_exercises.values():
  total_exercises += num

print(total_exercises)

# values as a list
print(list(num_exercises.values()))


''''''''''''''''''''''''''''''''''''''''''''''''
"""
  Get All Items
    You can get both the keys and the values with the .items() method. 
    Like .keys() and .values(), it returns a dict_list object.

"""

biggest_brands = {"Apple": 184, "Google": 141.7, "Microsoft": 80, "Coca-Cola": 69.7, "Amazon": 64.8}

for company, value in biggest_brands.items():
 print(company + " has a value of " + str(value) + " billion dollars. ")

#  Apple has a value of 184 billion dollars.
# Google has a value of 141.7 billion dollars.
# Microsoft has a value of 80 billion dollars.
# Coca-Cola has a value of 69.7 billion dollars.
# Amazon has a value of 64.8 billion dollars.

pct_women_in_occupation = {"CEO": 28, "Engineering Manager": 9, "Pharmacist": 58, "Physician": 40, "Lawyer": 37, "Aerospace Engineer": 9}

for position, pct in pct_women_in_occupation.items():
  print("Women make up " + str(pct) + " percent of " + position + "s.")

# Women make up 28 percent of CEOs.
# Women make up 9 percent of Engineering Managers.
# Women make up 58 percent of Pharmacists.
# Women make up 40 percent of Physicians.
# Women make up 37 percent of Lawyers.
# Women make up 9 percent of Aerospace Engineers.

print(pct_women_in_occupation.items())
print(list(pct_women_in_occupation.items()))

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
"""
Review

"""
tarot = { 1:	"The Magician", 2:	"The High Priestess", 3:	"The Empress", 4:	"The Emperor", 5:	"The Hierophant", 6:	"The Lovers", 7:	"The Chariot", 8:	"Strength", 9:	"The Hermit", 10:	"Wheel of Fortune", 11:	"Justice", 12:	"The Hanged Man", 13:	"Death", 14:	"Temperance", 15:	"The Devil", 16:	"The Tower", 17:	"The Star", 18:	"The Moon", 19:	"The Sun", 20:	"Judgement", 21:	"The World", 22: "The Fool"}

# STEP 1
# Empty dict
spread = {}

# STEP 2
# pop()  assigned the return from pop() to the new empty dict
spread["past"] = tarot.pop(13)

# STEP 3
# pop()  assigned the return from pop() to the new empty dict
spread["present"] = tarot.pop(22)

# STEP 4
# pop()  assigned the return from pop() to the new empty dict
spread["future"] = tarot.pop(10)

# This also assigned the value of key 10 but do not remove it from dict tarot
#spread["future"] = tarot[10]


for card, prediction in spread.items():
  print("Your "+ card +" is the "+ prediction +" card.")

  # Usin format f to print statement
  print(f"Your {card} is the {prediction} card.")

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
"""
  The code below contains a dictionary called deck_of_cards that contains all 52 cards 
  in a standard deck and their associated values.
  
  Remove all of the aces from deck_of_cards.
"""
deck_of_cards = {'Ace of Spades': 1, '2 of Spades': 2, '3 of Spades': 3,  '4 of Spades': 4, '5 of Spades': 5, '6 of Spades': 6, 
                 '7 of Spades': 7, '8 of Spades': 8, '9 of Spades': 9, '10 of Spades': 10, 'Jack of Spades': 10, 
                 'Queen of Spades': 10, 'King of Spades': 10, 'Ace of Diamonds': 1, '2 of Diamonds': 2, '3 of Diamonds': 3,  
                 '4 of Diamonds': 4, '5 of Diamonds': 5, '6 of Diamonds': 6, '7 of Diamonds': 7, '8 of Diamonds': 8, 
                 '9 of Diamonds': 9, '10 of Diamonds': 10, 'Jack of Diamonds': 10, 'Queen of Diamonds': 10, 
                 'King of Diamonds': 10, 'Ace of Hearts': 1, '2 of Hearts': 2, '3 of Hearts': 3,  '4 of Hearts': 4, 
                 '5 of Hearts': 5, '6 of Hearts': 6, '7 of Hearts': 7, '8 of Hearts': 8, '9 of Hearts': 9, 
                 '10 of Hearts': 10, 'Jack of Hearts': 10, 'Queen of Hearts': 10, 'King of Hearts': 10, 'Ace of Clubs': 1, 
                 '2 of Clubs': 2, '3 of Clubs': 3,  '4 of Clubs': 4, '5 of Clubs': 5, '6 of Clubs': 6, '7 of Clubs': 7, 
                 '8 of Clubs': 8, '9 of Clubs': 9, '10 of Clubs': 10, 'Jack of Clubs': 10, 'Queen of Clubs': 10, 
                 'King of Clubs': 10} 

# Write your code below
aces = [
  'Ace of Spades',
  'Ace of Diamonds',
  'Ace of Hearts', 
  'Ace of Clubs'
]

for ace in aces:
  deck_of_cards.pop(ace)

print(deck_of_cards)