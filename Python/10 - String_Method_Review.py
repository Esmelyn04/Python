"""
Over this lesson you've learned:

.upper(), .title(), and .lower() adjust the casing of your string.
.split() takes a string and creates a list of substrings.
.join() takes a list of strings and creates a string.
.strip() cleans off whitespace, or other noise from the beginning and end of a string.
.replace() replaces all instances of a character/string in a string with another character/string.
.find() searches a string for a character/string and returns the index value that character/string is found at.
.format() allows you to interpolate a string with variables.

"""




highlighted_poems = "Afterimages:Audre Lorde:1997,  The Shadow:William Carlos Williams:1915, Ecstasy:Gabriela Mistral:1925,   Georgia Dusk:Jean Toomer:1923,   Parting Before Daybreak:An Qi:2014, The Untold Want:Walt Whitman:1871, Mr. Grumpledump's Song:Shel Silverstein:2004, Angel Sound Mexico City:Carmen Boullosa:2013, In Love:Kamala Suraiyya:1965, Dream Variations:Langston Hughes:1994, Dreamwood:Adrienne Rich:1987"

# STEP 1.
print(highlighted_poems)

# STEP 2.
highlighted_poems_list = highlighted_poems.split(",")
# STEP 3.
print("\n", "String separated by commas ',' :")
print("\n", highlighted_poems_list)

# STEP 4.
highlighted_poems_stripped = []
  # remove whitespace using".strip()" in each element of the list
  # append() the new element without whitespace to the new list 
for strip in highlighted_poems_list:
  highlighted_poems_stripped.append(strip.strip())

# Step 5.
print("\n", "String with whitespaces removed:")
print("\n", highlighted_poems_stripped)

# Step 6.
highlighted_poems_details = []
# STEP 7.
for strip in highlighted_poems_stripped:
  highlighted_poems_details.append(strip.split(':'))

print("\n", "String separated by ':' :")
print("\n", highlighted_poems_details)

# STEP 8.
titles = []
poets = []
dates = []

# STEP 9.
for element in highlighted_poems_details:
  titles.append(element[0])
  poets.append(element[1])
  dates.append(element[2])

# STEP 10.
print("\n", "String in format title, poet, dates :", "\n")
for poem in range(0, len(highlighted_poems_details)):
  print("The poem {} was published by {} in {}.".format(titles[poem], poets[poem], dates[poem]))






