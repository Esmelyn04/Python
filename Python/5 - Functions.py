"""
INTRODUCTION TO FUNCTIONS

    -What problems arise in our programs without functions
    -What functions are and how to write them
    -How whitespace plays an important role in how a program will execute our code and more importantly distinguish function code from non-function code
    -How to pass input values into our functions using parameters and arguments
    -The difference between built-in and user-defined functions and some common built-in functions python offers
    -How we can reuse function output with the return keyword, as well as multiple returns.
    -Where variables can be accessed in our programs that use functions
    -Let s practice putting all these concepts together!
"""


def trip_planner_welcome(name):
  print("Welcome to tripplanner v1.0 " + name)

trip_planner_welcome("Esmelyn")

def estimated_time_rounded(estimated_time):
  rounded_time = round(estimated_time)

  return rounded_time

estimate = estimated_time_rounded(2.5)

def destination_setup(origin, destination, estimated_time, mode_of_transport = "Car"):
  print("Your trip starts off in " + origin)
  print("And you are traveling to " + destination)
  print("You will be traveling by " + mode_of_transport)
  print("It will take approximately " + str(estimated_time) + " hours")

destination_setup(
  origin = "New York",
  destination = "Orlando",
  estimated_time = estimate
  )

print("\n")


destination_setup(
  origin = "Santo Domingo",
  destination = "New York",
  estimated_time = estimate
  )

