"""
    Reading a File
    with open() as ___file

    Iterating Through Lines
    .readlines()

    Reading a Line
    .readline()

    Writing a File
    'w'
    with open('file.txt', 'w') as __writeFile:
    
    Appending to a File
    'a'
    with open('file.txt', 'a') as ____writeFile:
    
    Open file without using "with"
    Old way to open files
    We need to open() and then close() the file before continue

    What Is a CSV File?
    Comma-Separated Values

    Reading a CSV File
    using the csv library's DictReader object. 
    import csv
    csv.DictReader() - convert csv to a dictiorary

    Reading Different Types of CSV Files
    delimiter parameter, 
    which is the string that's used to delineate separate fields in the CSV

     Writing a CSV File
    .writeheader() - First we want the headers, so we call .writeheader() on the writer object.
    .writerow() - We call output_writer.writerow() with the item dictionaries which writes each line to the CSV file.

    Reading a JSON File
    json.load() create a Python dictionary out of the file.

    Writing a JSON File
    json.dump() method to write to the file. 
    json.dump() takes two arguments: first the data object, then the file object you want to save.
"""


"""
    Reading a File
    with open() as ___
"""

with open('13 - welcome.txt') as text_file:
#   print(text_file.read())
  text_data = text_file.read()
  print(text_data)
  print(text_data)


"""
    Iterating Through Lines
    .readlines()
"""
print("\n", "readlines(): ")
with open("13 - how_many_lines.txt") as lines_doc:
  for line in lines_doc.readlines():
    print(line)


"""
    Reading a Line
    .readline()
"""
print("\n readline(): ")
with open("13 - just_the_first.txt") as first_line_doc:
  first_line = first_line_doc.readline()
  print("First line: \n", first_line)

  second_line = first_line_doc.readline()
  print("Second line : \n", second_line)

"""
    Writing a File
    'w'
    with open('file.txt', 'w') as writeFile:
"""
with open("13 - bad_bands.txt", "w") as bad_bands_doc:
  bad_bands_doc.write("No Metallica")


"""
    Appending to a File
    'a'
    with open('file.txt', 'a') as ____writeFile:

"""
with open("13 - cool_dogs.txt", "a") as cool_dogs_file:
  cool_dogs_file.write("Air Buddy\n")
  # cool_dogs_file.write("\nAir Buddy")

"""
  Open file without using "with"
  Old way to open files
  We need to open() and then close() the file before continue

"""
fun_cities_file = open('13 - fun_cities.txt', 'a')

# We can now append a line to "fun_cities".
fun_cities_file.write("Montreal")

# But we need to remember to close the file
fun_cities_file.close()

"""
  What Is a CSV File?
  Comma-Separated Values
"""
with open('13 - logger.csv') as log_csv_file:
  print(log_csv_file.read())

"""
  Reading a CSV File
  using the csv library's DictReader object. 
  import csv
  csv.DictReader() - convert csv to a dictiorary
"""
import csv

list_of_email_addresses = []
with open('13 - logger.csv', newline='') as users_csv:
  user_reader = csv.DictReader(users_csv)
  for row in user_reader:
    list_of_email_addresses.append(row['Email'])

print(list_of_email_addresses)
print("\n")


import csv

with open('13 - cool_csv.csv') as cool_csv_file:
  cool_csv_dict = csv.DictReader(cool_csv_file)
  for row in cool_csv_dict:
    print(row["Cool Fact"])

print("\n")

"""
  Reading Different Types of CSV Files
  delimiter parameter, 
  which is the string that's used to delineate separate fields in the CSV

"""

import csv

# csv using ';' as delimiter
with open('13 - addresses.csv', newline='') as addresses_csv:
  address_reader = csv.DictReader(addresses_csv, delimiter=';')
  for row in address_reader:
    print(row['Address'])

print("\n")

# csv using '@' as delimiter
import csv

with open('13 - books.csv') as books_csv:
  books_reader = csv.DictReader(books_csv, delimiter = "@")
  isbn_list = []
  for row in books_reader:
    isbn_list.append(row['ISBN'])

  print(isbn_list)

print('\n')

"""
  Writing a CSV File

  .writeheader() - First we want the headers, so we call .writeheader() on the writer object.
  .writerow() - We call output_writer.writerow() with the item dictionaries which writes each line to the CSV file.
"""

big_list = [{'name': 'Fredrick Stein', 'userid': 6712359021, 'is_admin': False}, {'name': 'Wiltmore Denis', 'userid': 2525942, 'is_admin': False}, {'name': 'Greely Plonk', 'userid': 15890235, 'is_admin': False}, {'name': 'Dendris Stulo', 'userid': 572189563, 'is_admin': True}] 

import csv

with open('13 - output.csv', 'w') as output_csv:
  fields = ['name', 'userid', 'is_admin']
  output_writer = csv.DictWriter(output_csv, fieldnames=fields)

  output_writer.writeheader()
  for item in big_list:
    output_writer.writerow(item)

''''''''''''''''''''''''''''''''''''''''''

access_log = [{'time': '08:39:37', 'limit': 844404, 'address': '1.227.124.181'}, {'time': '13:13:35', 'limit': 543871, 'address': '198.51.139.193'}, {'time': '19:40:45', 'limit': 3021, 'address': '172.1.254.208'}, {'time': '18:57:16', 'limit': 67031769, 'address': '172.58.247.219'}, {'time': '21:17:13', 'limit': 9083, 'address': '124.144.20.113'}, {'time': '23:34:17', 'limit': 65913, 'address': '203.236.149.220'}, {'time': '13:58:05', 'limit': 1541474, 'address': '192.52.206.76'}, {'time': '10:52:00', 'limit': 11465607, 'address': '104.47.149.93'}, {'time': '14:56:12', 'limit': 109, 'address': '192.31.185.7'}, {'time': '18:56:35', 'limit': 6207, 'address': '2.228.164.197'}]
fields = ['time', 'address', 'limit']

import csv

with open('13 - logger_02.csv', 'w') as logger_csv:
  log_writer = csv.DictWriter(logger_csv, fields)
  log_writer.writeheader()

  for log in access_log:
    log_writer.writerow(log)

print(type(log_writer))
print("\n")

"""
  Reading a JSON File
  json.load() create a Python dictionary out of the file.
"""

import json

with open('13 - purchase_14781239.json') as purchase_json:
  purchase_data = json.load(purchase_json)

print(purchase_data['user'])
# Prints 'ellen_greg'
''''''''''''''''''''''''''''''''

import json

with open("13 - message.json") as message_json:
  message = json.load(message_json)
  print(message)

''''''''''''''''''''''''''''''''''''''''''
"""
  Writing a JSON File

  json.dump() method to write to the file. 
  json.dump() takes two arguments: first the data object, then the file object you want to save.
"""

turn_to_json = {
  'eventId': 674189,
  'dateTime': '2015-02-12T09:23:17.511Z',
  'chocolate': 'Semi-sweet Dark',
  'isTomatoAFruit': True
}

import json

with open('13 - output.json', 'w') as json_file:
  json.dump(turn_to_json, json_file)

''''''''''''''''''''''''''''''''''''''''''

data_payload = [
  {'interesting message': 'What is JSON? A web application\'s little pile of secrets.',
   'follow up': 'But enough talk!'}
]

import json

with open('13 - data.json', 'w') as data_json:
  json.dump(data_payload, data_json)