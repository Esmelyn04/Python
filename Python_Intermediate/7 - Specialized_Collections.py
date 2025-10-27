"""
        Introduction to Python Sets

            - Unordered
            - Not duplicates
            - elements cannot be modified

            A set is a group of elements that are unordered and do not contain duplicates.
        
"""



"""
        Creating a Set
"""

# Creating a set with curly braces
music_genres = {'country', 'punk', 'rap', 'techno', 'pop', 'latin'}

# Creating a set from a list using set()
music_genres_2 = set(['country', 'punk', 'rap', 'techno', 'pop', 'latin'])

# Creating a set from a list that contains duplicates
music_genres_3 = set(['country', 'punk', 'rap', 'pop', 'pop', 'pop'])
print(music_genres_3)
# Output => {'country', 'punk', 'pop', 'rap'}

# Creating a set with any combination of data types
music_different = {70, 'music times', 'categories', True , 'country', 45.7}
print(music_different)
# Output => {True, 'categories', 70, 'music times', 45.7, 'country'}


# Creating an empty set using the set() constructor
empty_genres = set() 
# Doing set = {} will define a dictionary rather than a set.  

# Creating a set with list comprehension
items = ['country', 'punk', 'rap', 'techno', 'pop', 'latin']

music_genres = {category for category in items if category[0] == 'p'}
print(music_genres)
# Output => {'punk', 'pop'}

''''''''''''''''''''''''''''''''
genre_results = ['rap', 'classical', 'rock', 'rock', 'country', 'rap', 'rock', 'latin', 
                 'country', 'k-pop', 'pop', 'rap', 'rock', 'k-pop',  'rap', 'k-pop', 'rock', 
                 'rap', 'latin', 'pop', 'pop', 'classical', 'pop', 'country', 'rock', 'classical', 
                 'country', 'pop', 'rap', 'latin']

survey_genres = set(genre_results)
print(survey_genres)
# Output => {'country', 'pop', 'latin', 'classical', 'k-pop', 'rap', 'rock'}

# survey_abbreviated = set([genre[0:3] for genre in survey_genres])
# print(survey_abbreviated)
# Output => {'cla', 'pop', 'lat', 'cou', 'roc', 'rap', 'k-p'}

survey_abbreviated2 = {genre[0:3] for genre in genre_results}
print(survey_abbreviated2)
# Output => {'cla', 'pop', 'lat', 'cou', 'roc', 'rap', 'k-p'}

''''''''''''''''''''''''''''''''''''''''''''''''
"""
        Creating a Frozenset

            - frozenset()
            - Unmutable
            - Remember that using a frozenset means that you cannot modify the elements inside of it.
"""

# Creating a frozenset from a list
frozen_music_genres = frozenset(['country', 'punk', 'rap', 'techno', 'pop', 'latin'])

# Create an empty frozenset:
empty_frozen_music_genres = frozenset()

top_genres = ['rap', 'rock', 'pop']


''''''''''''''''''''''''''''''''''''''''''''''''
"""create a frozenset called frozen_top_genres from the top_genres data. Print our frozen_top_genres to see it!"""

# Write your code below!
frozen_top_genres = frozenset(top_genres)
print(frozen_top_genres)
#Output => frozenset({'rock', 'rap', 'pop'})


''''''''''''''''''''''''''''''''''''''''''''''''
"""
        Adding to a Set

            - .add() - single element

            - .update() - multiple elements

"""

# The .add() method can add a single element to the set.

# Create a set to hold the song tags
song_tags = {'country', 'folk', 'acoustic'}

# Add a new tag to the set and try to add a duplicate.
song_tags.add('guitar')
song_tags.add('country')

print(song_tags)
# Output => {'country', 'acoustic', 'guitar', 'folk'}

''''''''''''''''''''''''''

# The .update() method can add multiple elements.

# Create a set to hold the song tags
song_tags = {'country', 'folk', 'acoustic'}

# Add more tags using a hashable object (such as a list of elements)
other_tags = ['live', 'blues', 'acoustic']
song_tags.update(other_tags)

print(song_tags)
#Output => {'acoustic', 'folk', 'country', 'live', 'blues'}

''''''''''''''''''''''''''''''''''''''''''

song_data = {'Retro Words': ['pop', 'warm', 'happy', 'electric']}

user_tag_1 = 'warm'
user_tag_2 = 'exciting'
user_tag_3 = 'electric'

# Checkpoint 1 - create a new set called tag_set from the original song’s tags located in song_data.
tag_set = set(song_data['Retro Words'])

# Checkpoint 2 - Next, add the three user tag strings to tag_set.
tag_set.add(user_tag_1)
tag_set.add(user_tag_2)
tag_set.add(user_tag_3)

# or tag_set.update([user_tag_1, user_tag_2, user_tag_3])

# Checkpoint 3 - Finally, update song_data so that the value of the key, 'Retro Words' is equal to the updated tag set.
song_data = {'Retro Words': tag_set}
print(song_data)
# Output => {'Retro Words': {'warm', 'happy', 'exciting', 'pop', 'electric'}}


''''''''''''''''''''''''''''''''''''''''''''''''
"""
        Removing From a Set

            - .remove() - method searches for an element within the set and removes it if it exists, otherwise, a KeyError is thrown.

            - .discard() - method works the same way but does not throw an exception if an element is not present.

"""

# .remove()

# Given a list of song tags
song_tags = {'guitar', 'acoustic', 'folk', 'country', 'live', 'blues'}

# Remove an existing element
song_tags.remove('folk')
print(song_tags)
# Output => {'blues', 'acoustic', 'country', 'guitar', 'live'}

# Try removing a non-existent element
# song_tags.remove('fiddle')
# Output => KeyError: 'fiddle'


''''''''''''''

# .discard()

# Given a list of song tags
song_tags = {'guitar', 'acoustic', 'folk', 'country', 'live', 'blues'}

# Try removing a non-existent element but with the discard method
song_tags.discard('guitar')
print(song_tags)
# Output => {'folk', 'acoustic', 'blues', 'live', 'country'}


# Try removing a non-existent element but with the discard method
song_tags.discard('fiddle')
print(song_tags)
# Output => {'folk', 'acoustic', 'blues', 'live', 'country'}

''''''''''''''''''''''''''

song_data_users = {'Retro Words': ['pop', 'onion', 'warm', 'helloworld', 'happy', 'spam', 'electric']}

# Checkpoint 1 -  Create a set called tag_set and store the tag data for 'Retro Words'.
tag_set = set(song_data_users['Retro Words'])

# Checkpoint 2 - Remove the tags which are unrelated to music. In this case, remove the tags: 'onion', 'helloworld', and 'spam'.
tag_set.remove('onion')
tag_set.remove('helloworld')
tag_set.remove('spam')

# Checkpoint 3 - For the last step, replace the value of the key, 'Retro Words' inside of song_data_users so that it is equal to the updated tag set.
song_data_users = {'Retro Words': tag_set}
print(song_data_users)
# Output => {'Retro Words': {'electric', 'warm', 'happy', 'pop'}}


''''''''''''''''''''''''''''''''''''''''''''''''
"""
        Finding Elements in a Set

            - In Python, set and frozenset items cannot be accessed by a specific index. 
              This is due to the fact that both containers are unordered and have no indices. 

            - in
            - However, like most other Python containers, we can use the in keyword to test if an element is in a set or frozenset.
            
"""

# Given a list of song tags
song_tags = {'guitar', 'acoustic', 'folk', 'country', 'live', 'blues'}

# Print the result of testing whether 'country' is in the set of tags or not
print('country' in song_tags)
# Output => True

# This also works for frozenset
frozen_tags = frozenset(song_tags)
print('rock' in frozen_tags)
# Output => False

''''''''''''''''''''

allowed_tags = ['pop', 'hip-hop', 'rap', 'dance', 'electronic', 'latin', 'indie', 'alternative rock', 'classical', 'k-pop', 'country', 'rock', 'metal', 'jazz', 'exciting', 'sad', 'happy', 'upbeat', 'party', 'synth', 'rhythmic', 'emotional', 'relationship', 'warm', 'guitar', 'fiddle', 'romance', 'chill', 'swing']

song_data_users = {'Retro Words': ['pop', 'explosion', 'hammer', 'bomb', 'warm', 'due', 'writer', 'happy', 'horrible', 'electric', 'mushroom', 'shed']}

# Checkpoint 1 - store the tag data from song_data_users into a set called tag_set.
tag_set = set(song_data_users['Retro Words'])

# Checkpoint 2 Create a list called bad_tags. Then, iterate through each element of tag_set, adding tags to bad_tags that don’t belong.
bad_tags = []
for tag in tag_set:
    if tag not in allowed_tags:
        bad_tags.append(tag)

# Checkpoint 3 - Now, let’s remove all the incorrect tags from tag_set. 
#                Using the collected bad_tags, write another loop to iterate over each of the tags in bad_tags, 
#                and remove the elements from tag_set so we have only the allowed tags.

for tag in bad_tags:
    tag_set.remove(tag)
print(tag_set)

# Checkpoint 4 - Finally, replace the value of the key, 'Retro Words' inside of song_data_users so that it is equal to the updated tag set.
song_data_users['Retro Words'] = tag_set
print(song_data_users)

''''''''''''''''''''''''''''''''''''''''''''''''
"""
        Introduction to Set Operations

        - Unions
        - Intersections (and Intersection Updates)
        - Defferences (and Difference Updates)
        - Symmetric Differnces (and Symmetric Difference Updates)


"""

"""
        Set Union

            - we can return the union of two sets. 
            - Doing so will return a new set or frozenset containing all elements from both sets without duplicates.
            - The return value takes the form of the left operand.

            - union()
            - | operator
"""
# Using union()

# Given a set and frozenset of song tags for two python related hits
prepare_to_py = {'rock', 'heavy metal', 'electric guitar', 'synth'}

py_and_dry = frozenset({'classic', 'rock', 'electric guitar', 'rock and roll'})

# Get the union using the .union() method
combined_tags = prepare_to_py.union(py_and_dry)
print(combined_tags)
# Output => {'electric guitar', 'classic', 'heavy metal', 'rock and roll', 'rock', 'synth'}

''''''''''''''

# Using |
# Get the union using the | operator
frozen_combined_tags = py_and_dry | prepare_to_py
print(frozen_combined_tags)
# Output => frozenset({'electric guitar', 'rock and roll', 'rock', 'synth', 'heavy metal', 'classic'})

"""
    Note that the return value in both methods takes the form of the left operand. 

    - In the first example since prepare_to_py() called the union() function, so the result was a regular set. 
    - In the second example, since py_and_dry was the left operand, the end result was a frozenset.
"""

''''''''''''''''''
# To improve the logic for adding user tags to songs in the app, we can use the union of tag sets! Our team has provided us two dictionaries.
# The first dictionary (song_data) contains song data including tags from the original artists, while the second dictionary (user_tag_data) 
# includes tags that have been added by users. Let’s attempt to merge the tag sets together so we have a full collection of tags.

# 1. First, create an empty dictionary called new_song_data which will hold the merged tag data.
# 2. Our goal now is to consolidate the tags into one dictionary for each category. To accomplish this we need to:
#   - Loop over song_data.items() (all the items in song_data)
#   - On each iteration of the loop, create a set for each category of tags. This will require creating two new sets, one for song_data and one for user_tag_data.
#   - In addition to creating the sets on each iteration, create a new key inside of new_song_data for each category and set the value to be a union of the two new sets.

song_data = {'Retro Words': ['pop', 'warm', 'happy', 'electronic'],
             'Wait For Limit': ['rap', 'upbeat', 'romance'],
             'Stomping Cue': ['country', 'fiddle', 'party'],
             'Lowkey Space': ['electronic', 'dance', 'synth']}

user_tag_data = {'Lowkey Space': ['party', 'synth', 'fast', 'upbeat'],
                 'Retro Words': ['happy', 'electronic', 'fun', 'exciting'],
                 'Wait For Limit': ['romance', 'chill', 'rap', 'rhythmic'], 
                 'Stomping Cue': ['country', 'swing', 'party', 'instrumental']}


# Checkpoint 1
new_song_data = {}

# Checkpoint 2
for key, val in song_data.items():
    song_tag_set = set(val)                           
    user_tag_set = set(user_tag_data[key])

    new_song_data[key] = song_tag_set | user_tag_set
    # or
    # new_song_data[key] = song_tag_set.union(user_tag_set)

print(new_song_data)


''''''''''''''''''''''''''''''''''''''

"""
        Set Intersection

            - we can return which items two sets have in common.
            - The return value takes the form of the left operand.(set ot frozenset)

            - .intersection()
            - & operator

            - In addition to a regular intersection, the set container can also use a method called .intersection_update(). 
              Instead of returning a new set, the original set is updated to contain the result of the intersection.
"""

# Given a set and frozenset of song tags for two python related hits
prepare_to_py = {'rock', 'heavy metal', 'electric guitar', 'synth'}

py_and_dry = frozenset({'classic', 'rock', 'electric guitar', 'rock and roll'})

# Find the intersection between them while providing the `frozenset` first.
frozen_intersected_tags = py_and_dry.intersection(prepare_to_py)
print(frozen_intersected_tags)
# Output => frozenset({'electric guitar', 'rock'})

# Find the intersection using the operator `&` and providing the normal set first
intersected_tags = prepare_to_py & py_and_dry
print(intersected_tags)
# Output => {'rock', 'electric guitar'}

''''''''''''''''''''''''''
# We want to add a feature to our app which will recommend songs based on the most recent songs a user has listened to. 
# One way we can do this is by using the intersection of the recent song tags. Let’s use the intersection of these tags to find which other songs are similar.

# 1. First, create a variable called tags_int that stores the intersection between the tags for the user_recent_songs two recent songs 'Retro Words' and 'Lowkey Space'. 
#    Remember to convert each list into a set to perform the operation.

# 2. Now, let’s find the recommended songs based on the common tags we found in the previous step.
#     - Find all other songs in song_data which have these tags. Store the songs which have any matching tags into a dictionary called recommended_songs. 
#       Make sure that you do not add any songs which the user has listened to recently!



song_data = {'Retro Words': ['pop', 'warm', 'happy', 'electronic', 'synth'],
             'Wait For Limit': ['rap', 'upbeat', 'romance'],
             'Stomping Cue': ['country', 'fiddle', 'party'],
             'Lowkey Space': ['electronic', 'dance', 'synth', 'upbeat'],
             'Back To Art': ['pop', 'sad', 'emotional', 'relationship'],
             'Blinding Era': ['rap', 'intense', 'moving', 'fast'],
             'Down To Green Hills': ['country', 'relaxing', 'vocal', 'emotional'],
             'Double Lights': ['electronic', 'chill', 'relaxing', 'piano', 'synth']}

user_recent_songs = {'Retro Words': ['pop', 'warm', 'happy', 'electronic', 'synth'],
                     'Lowkey Space': ['electronic', 'dance', 'synth', 'upbeat']}

# Checkpoint 1
tags_int = set(user_recent_songs['Retro Words']) & set(user_recent_songs['Lowkey Space'])

# Checkpoint 2
recommended_songs = {}
for key, val in song_data.items():
    for tag in val:
        if tag in tags_int:
            if key not in user_recent_songs:
                recommended_songs[key] = val

print(recommended_songs)
# Outpu => {'Double Lights': ['electronic', 'chill', 'relaxing', 'piano', 'synth']}


''''''''''''''''''''''''''''''''''''''

"""
        Set Difference

            - we can return elements which which contains only the elements from the first set which are not found in the second set. 
            - The return value takes the form of the left operand.(set ot frozenset)

            -   .difference
            -   - operator

            - This operation also supports an updating version of the method. You can use .difference_update() to update the original set 
              with the result instead of returning a new set or frozenset object.
"""

# Given a set and frozenset of song tags for two python related hits
prepare_to_py = {'rock', 'heavy metal', 'electric guitar', 'synth'}

py_and_dry = frozenset({'classic', 'rock', 'electric guitar', 'rock and roll'})

# Find the elements which are only in prepare_to_py using .difference()
only_in_prepare_to_py = prepare_to_py.difference(py_and_dry)
print(only_in_prepare_to_py)
#Output => {'heavy metal', 'synth'}

# Find the elements which are only in py_and_dry using operator -
only_in_py_and_dry = py_and_dry - prepare_to_py
print(only_in_py_and_dry)
#Output => frozenset({'rock and roll', 'classic'})

''''''''''''''''''''''''''''''''''''''''''

# 1.
# In order to try and increase the accuracy of your app’s song recommendations, we have decided to add some logic that will find the differences 
# between liked and disliked songs. We will create another recommended dictionary of songs based on these differences.
# Create a new variable called tag_diff that is the set difference between the tags inside of the one song of user_liked_song and 
# the one song of user_disliked_song. Don’t forget to convert the list of tags into a set to perform this operation!

# 2.
# Now that you know the difference in tags between the liked song and disliked song, use those tags to find any songs from song_data which contain them.
# Make sure not to include the liked and disliked songs. Store the newly found songs into a dictionary called recommended_songs.
# Print recommended_songs to see the result!


song_data = {'Retro Words': ['pop', 'warm', 'happy', 'electronic', 'synth'],
             'Wait For Limit': ['rap', 'upbeat', 'romance', 'relationship'],
             'Stomping Cue': ['country', 'fiddle', 'party'],
             'Lowkey Space': ['electronic', 'dance', 'synth', 'upbeat'],
             'Back To Art': ['pop', 'sad', 'emotional', 'relationship'],
             'Blinding Era': ['rap', 'intense', 'moving', 'fast'],
             'Down To Green Hills': ['country', 'relaxing', 'vocal', 'emotional'],
             'Double Lights': ['electronic', 'chill', 'relaxing', 'piano', 'synth']}

user_liked_song = {'Back To Art': ['pop', 'sad', 'emotional', 'relationship']}
user_disliked_song = {'Retro Words': ['pop', 'warm', 'happy', 'electronic', 'synth']}

# Checkpoint 1
# tag_diff = set(user_liked_song['Back To Art']) - set(user_disliked_song['Retro Words'])

tag_diff = set(user_liked_song['Back To Art']).difference(set(user_disliked_song['Retro Words']))

# Checkpoint 2
recommended_songs = {}
for key, val in song_data.items():
    for tag in val:
        if tag in tag_diff:
            if key not in user_liked_song and key not in user_disliked_song:
                recommended_songs[key] = val

print(recommended_songs)
# Output => {'Wait For Limit': ['rap', 'upbeat', 'romance', 'relationship'], 'Down To Green Hills': ['country', 'relaxing', 'vocal', 'emotional']}


''''''''''''''''''''''''''''''''''''''

"""
        Set Symmetric Difference

            - we can return elements which which are in one or the other, but not both. In other words, elements that are unique to each set.
            - The return value takes the form of the left operand.(set ot frozenset)

            -   .symmetric_difference()
            -   ^ operator

            - We can also update the original set using this operation by using the .symmetric_difference_update() method to update the original set 
              with the result instead of returning a new set or frozenset object.
"""

# Given a set and frozenset of song tags for two python related hits
prepare_to_py = {'rock', 'heavy metal', 'electric guitar', 'synth'}

py_and_dry = frozenset({'classic', 'rock', 'electric guitar', 'rock and roll'})

# Find the elements which are exclusive to each song and not shared using the method using .symmetric_difference(
exclusive_tags = prepare_to_py.symmetric_difference(py_and_dry)
print(exclusive_tags)
# Output => {'heavy metal', 'synth', 'rock and roll', 'classic'}

# Find the elements which are exclusive to each song and not shared using the operator using ^ operator
frozen_exclusive_tags = py_and_dry ^ prepare_to_py
print(frozen_exclusive_tags)
# Output => frozenset({'synth', 'rock and roll', 'heavy metal', 'classic'})

''''''''''''''''''''''''''''''

    # 1.
    # The users of our app would like to be able to see which tags are unique between them and their friends. 
    # This means that the tags which are not shared between the user and their friend are shown. In order to find this, we can use the symmetric difference.
    # First, create a set called user_tags.
    # Use a loop to populate the set to contain all of the tags from the songs in user_song_history.

    # 2.
    # Next, repeat the same logic in order to collect all of the tags from the friend_song_history and store it in a set called friend_tags.

    # 3.
    # Finally, find the unique tags by getting the symmetric difference between user_tags and friend_tags.
    # Store the result in a set called unique_tags and then print it!



user_song_history = {'Retro Words': ['pop', 'warm', 'happy', 'electronic', 'synth'],
                     'Stomping Cue': ['country', 'fiddle', 'party'],
                     'Back To Art': ['pop', 'sad', 'emotional', 'relationship'],
                     'Double Lights': ['electronic', 'chill', 'relaxing', 'piano', 'synth']}

friend_song_history = {'Lowkey Space': ['electronic', 'dance', 'synth', 'upbeat'],
                     'Blinding Era': ['rap', 'intense', 'moving', 'fast'],
                     'Wait For Limit': ['rap', 'upbeat', 'romance', 'relationship'],
                     'Double Lights': ['electronic', 'chill', 'relaxing', 'piano', 'synth']}

# Checkpoint 1
user_tags = set()
for key, val in user_song_history.items():
    user_tags.update(set(val))

# Checkpoint 2
friend_tags = set()
for key, val in friend_song_history.items():
    friend_tags.update(set(val))

# Checkpoint 3
unique_tags = user_tags ^ friend_tags
print(unique_tags)
 # Output => {'fast', 'fiddle', 'romance', 'upbeat', 'happy', 'moving', 'party', 'country', 'emotional', 'sad', 'dance', 'intense', 'rap', 'warm', 'pop'}

"""

    Sets
    Sets Review
    Great Job! You have learned about many different ways to work with set and frozenset containers! We looked at:

    Creating a set or frozenset:

    For set containers, we can use curly braces {}, the set() constructor, or set comprehension.
    For frozenset containers, we can only use the frozenset() constructor.
    Adding items to a set:

    We can add items to a set individually using the .add() method.
    We can add multiple items at once using the .update() method.
    Removing items from a set:

    The .remove() method is used to remove elements from a set.
    The .discard() method can also be used to remove elements from a set. It does not throw a KeyError if the element is not found.
    Finding Elements:

    The in keyword can be used with set and frozenset containers to test if an element exists inside of them.
    Union:

    A union can be found using set or frozenset containers with the .union() method or | operator.
    Intersection:

    An intersection can be found using set or frozenset containers with the .intersection() method or & operator.
    Difference:

    The difference can be found using set or frozenset containers with the .difference() method or - operator.
    Symmetric Difference:

    The symmetric difference can be found using set or frozenset containers with the .symmetric_difference() method or ^ operator.

"""




"""
    1.
    For these checkpoints, we will review the different operations which you can perform on set and frozenset containers.

    First, create a frozenset called my_tags which contains the elements: 'pop', 'electronic', 'relaxing', 'slow', and 'synth'.

    2.
    Try finding the union of music_tags and my_tags, but make sure to return the result as a frozenset. Store the result in a variable called frozen_tag_union.

    3.
    Now store the intersection of music_tags and my_tags into a variable called regular_tag_intersect. Make sure that it is stored as a normal set this time.

    4.
    Now try finding the difference of my_tags with music_tags. Store this result in a variable called frozen_tag_difference. The type of the result should be a frozenset.

    5.
    Finally, get the symmetric difference of music_tags with my_tags and store it in a variable called regular_tag_sd. The result should should be a set and not a frozenset.

"""

music_tags = {'pop', 'warm', 'happy', 'electronic', 'synth', 'dance', 'upbeat'}

# Checkpoint 1
my_tags = frozenset(['pop', 'electronic', 'relaxing', 'slow', 'synth'])

# Checkpoint 2
frozen_tag_union = my_tags | music_tags
print(frozen_tag_union)
# Output => frozenset({'upbeat', 'pop', 'warm', 'happy', 'slow', 'electronic', 'relaxing', 'dance', 'synth'})

# Checkpoint 3
regular_tag_intersect = music_tags & my_tags
print(regular_tag_intersect)
# Output => {'electronic', 'pop', 'synth'}


# Checkpoint 4
frozen_tag_difference = my_tags - music_tags
print(frozen_tag_difference)
# Output => frozenset({'slow', 'relaxing'})

# Checkpoint 5
regular_tag_sd = music_tags ^ my_tags
print(regular_tag_sd)
# Output => {'happy', 'slow', 'warm', 'upbeat', 'relaxing', 'dance'}