"""Formatting Methods"""
"""
    .lower() returns the string with all lowercase characters.

    .upper() returns the string with all uppercase characters.

    .title() returns the string in title case, which means the first letter of each word is capitalized.

    .split() is performed on a string, takes one argument, and returns a list of substrings found between the given argument
             If you do not provide an argument for .split() it will default to splitting at spaces.

    .join() is essentially the opposite of .split(), it joins a list of strings together with a given delimiter.

    .strip(). Stripping a string removes all whitespace characters from the beginning and end.

    .replace(). Replace takes two arguments and replaces all instances of the first argument in a string with the second argument.

    .find() takes a string as an argument and searching the string it was run on for that string. It then returns the first index value where that string is located.
            
    in     Remember to use => __"py" in "python" => return True___ to seach for a substring in a string

    .format() takes variables as an argument and includes them in the string that it is run on. You include {} marks as placeholders for where those variables will be imported.

"""

# .title() and .lower()
poem_title = "spring storm"
poem_author = "William Carlos Williams"

poem_title_fixed = poem_title.title()
print(poem_title)
print(poem_title_fixed)

poem_author_fixed = poem_author.upper()
print(poem_author)
print(poem_author_fixed) 

# Output-only Terminal
# Output:
# spring storm
# Spring Storm
# William Carlos Williams
# WILLIAM CARLOS WILLIAMS

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# .split()
line_one = "The sky has given over"
line_one_words = line_one.split()

print(line_one_words)
# ['The', 'sky', 'has', 'given', 'over']


# .split(argument)
greatest_guitarist = "santana"
print(greatest_guitarist.split('n'))
# => ['sa', 'ta', 'a']

# .split('\n') new line
smooth_chorus = \
"""And if you said, "This life ain't good enough."
I would give my world to lift you up
I could change my life to better suit your mood
Because you're so smooth"""

chorus_lines = smooth_chorus.split('\n')

print(chorus_lines)
# ['And if you said, "This life ain\'t good enough."', 'I would give my world to lift you up', 
#  'I could change my life to better suit your mood', "Because you're so smooth"]

''''''''''''''''''''''''''''''''''''''''''''''''

# .join()
reapers_line_one_words = ["Black", "reapers", "with", "the", "sound", "of", "steel", "on", "stones"]

reapers_line_one = (" ".join(reapers_line_one_words))

print(reapers_line_one)
# Output:
# => Black reapers with the sound of steel on stones


santana_songs = ['Oye Como Va', 'Smooth', 'Black Magic Woman', 'Samba Pa Ti', 'Maria Maria']

santana_songs_csv = ','.join(santana_songs)

print(santana_songs_csv)
# => 'Oye Como Va,Smooth,Black Magic Woman,Samba Pa Ti,Maria Maria'

winter_trees_lines = ['All the complicated details', 'of the attiring and', 'the disattiring are completed!', 
                      'A liquid moon', 'moves gently among', 'the long branches.', 'Thus having prepared their buds', 
                      'against a sure winter', 'the wise trees', 'stand sleeping in the cold.']

winter_trees_full = '\n'.join(winter_trees_lines)
print(winter_trees_full)
# => 
# All the complicated details
# of the attiring and
# the disattiring are completed!
# A liquid moon
# moves gently among
# the long branches.
# Thus having prepared their buds
# against a sure winter
# the wise trees
# stand sleeping in the cold.


''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# .strip()
featuring = "           rob thomas                 "
print(featuring.strip())
# => 'rob thomas'


featuring = "!!!rob thomas       !!!!!"
print(featuring.strip('!'))
# => 'rob thomas  


toomer_bio = \
"""
Nathan Pinchback Tomer, who adopted the name Jean Tomer early in his literary career, 
was born in Washington, D.C. in 1894. Jean is the son of Nathan Tomer was a mixed-race freedman, 
born into slavery in 1839 in Chatham County, North Carolina. Jean Tomer is most well known for his first book Cane, 
which vividly portrays the life of African-Americans in southern farmlands.
"""

toomer_bio_fixed = toomer_bio.replace("Tomer", "Toomer" )
print(toomer_bio_fixed)
# =>
# Nathan Pinchback Toomer, who adopted the name Jean Toomer early in his literary career, 
# was born in Washington, D.C. in 1894. Jean is the son of Nathan Toomer was a mixed-race freedman, 
# born into slavery in 1839 in Chatham County, North Carolina. Jean Toomer is most well known for his first book Cane, 
# which vividly portrays the life of African-Americans in southern farmlands.


''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# .find()

print('smooth'.find('t'))
# => '4'

print("smooth".find('oo'))
# => '2'


god_wills_it_line_one = "The very earth will disown you"
disown_placement = god_wills_it_line_one.find("disown")

print(disown_placement)
# Output-only Terminal
# Output:
# 20


''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# .format()

def favorite_song_statement(song, artist):
  return "My favorite song is {} by {}.".format(song, artist)

print(favorite_song_statement("Smooth", "Santana"))
# => "My favorite song is Smooth by Santana."

def poem_title_card(title, poet):
  return "The poem \"{}\" is written by {}.".format(title, poet)

print(poem_title_card("I Hear America Singing", "Walt Whitman"))
# Output-only Terminal
# Output:
# The poem "I Hear America Singing" is written by Walt Whitman.

def favorite_song_statement(song, artist):
  return "My favorite song is {song} by {artist}.".format(song=song, artist=artist)

def favorite_song_statement(song, artist):
  # Using " = " the order of arguments doesn't matter.
  # this will have the same output as the above example
  return "My favorite song is {song} by {artist}.".format(artist=artist, song=song)


def poem_description(publishing_date, author, title, original_work):
  poem_desc = "The poem {title} by {author} was originally published in {original_work} in {publishing_date}.".format(publishing_date = publishing_date, 
                                                                                                                      author = author, 
                                                                                                                      title = title, 
                                                                                                                      original_work = original_work)
  return poem_desc

my_beard_description = poem_description(author = "Shel Silverstein",
                                        title = "My Beard",
                                        original_work = "Where the Sidewalk Ends",
                                        publishing_date = "1974")
print(my_beard_description)

# Output-only Terminal
# Output:
# The poem My Beard by Shel Silverstein was originally published in Where the Sidewalk Ends in 1974.