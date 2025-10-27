"""
Project to practice with List
"""

last_semester_gradebook = [["politics", 80], ["latin", 96], ["dance", 97], ["architecture", 65]]

# Your code below: 
subject = ["physics", "calculus", "poetry", "history"]
grades = [98, 97, 85, 88]

# Combine the subject and grades lists
gradebook = [["physics",98],["calculus",97],["poetry",85],["history",88]]
print(gradebook)

# append two item to the list
gradebook.append(["computer science", 100])
gradebook.append(["visual arts", 93])
print(gradebook)

# update "visual art" grade to +5
gradebook[5][1] += 5
print(gradebook)

# remove grade from "poetry" and append a new "Pass" grade
gradebook[2].remove(85)
gradebook[2].append("Pass")
print(gradebook, "\n")

# combine "contatenate" the last semester grade with gradebok
full_gradebook = last_semester_gradebook + gradebook
print(full_gradebook, "\n")
 
for grade in full_gradebook:
  print(grade)
