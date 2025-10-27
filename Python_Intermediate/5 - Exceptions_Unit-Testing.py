
"""
    The assert Statement

    The general syntax looks like this:

        assert <condition>, 'Message if condition is not met'
"""

def times_ten(number):
    return number * 100

result = times_ten(20)
# assert result == 200, 'Expected times_ten(20) to return 200, instead got ' + str(result)

    # Output => AssertionError: Expected times_ten(20) to return 200, instead got 2000

''''''''

destinations = {
  'BUD': 'Budapest',
  'CMN': 'Casablanca',
  'IST': 'Istanbul'
}
print('Welcome to Small World Airlines!')
print('What is the airport code of your travel destination?')


# Checkpoint 2

# EX: #1
# destination = 'HND'
# assert destination in destinations, 'Sorry, Small World currently does not fly to this destination!'

# # output => AssertionError: Sorry, Small World currently does not fly to this destination!

# EX: #2
destination = 'CMN'
assert destination in destinations, 'Sorry, Small World currently does not fly to this destination!'


# Checkpoint 1
city_name = destinations[destination]
print('Great! Retrieving information for your flight to ...' + city_name)


"""
    Unit Testing
"""
"   Let's say we wanted to test a single function (a single unit). "

# The unit we want to test
def times_ten(number):
    return number * 10

# A unit test function with a single test case
def test_multiply_ten_by_zero():
    assert times_ten(0) == 0, 'Expected times_ten(0) to return 0'


"   Here is an example of testing two extreme inputs:"

def test_multiply_ten_by_one_million():
    assert times_ten(1000000) == 10000000, 'Expected times_ten(1000000) to return 10000000'

def test_multiply_ten_by_negative_number():
    assert times_ten(-10) == -100, 'Expected times_ten(-10) to return -100'


''''''''''''''''''''''''''''''
"   Multiple unit test"

def get_nearest_exit(row_number):
  if row_number < 15:
    location = 'front'
  elif row_number < 30:
    location = 'middle'
  else:
    # Checkpoint 5
    location = 'back'
  return location

# Checkpoint 1
def test_row_1():
  assert get_nearest_exit(1) == 'front', 'The nearest exit to row 1 is in the front!'

# Checkpoint 2 
def test_row_20():
  assert get_nearest_exit(20) == 'middle', 'The nearest exit to row 20 is in the middle!'

#Checkpoint 3
def test_row_40():
  assert get_nearest_exit(40) == 'back', 'The nearest exit to row 40 is in the back!'

# Checkpoint 4
test_row_1()
test_row_20()
test_row_40()

"""
    Python's unitTest Framework
"""
print("\n ***** Python's unitTest Framework *****")
print("Uncomment unittest.main() to run\n")

# Importing unittest framework
# import unittest

# # Function that gets tested
# def times_ten(number):
#     return number * 100

# # Test class
# class TestTimesTen(unittest.TestCase):

#     def test_multiply_ten_by_zero(self):
#         self.assertEqual(times_ten(0), 0, 'Expected times_ten(0) to return 0')

#     def test_multiply_ten_by_one_million(self):
#         self.assertEqual(times_ten(1000000), 10000000, 'Expected times_ten(1000000) to return 10000000')

#     def test_multiply_ten_by_negative_number(self):
#         self.assertEqual(times_ten(-10), -100, 'Expected add_times_ten(-10) to return -100')

# # Run the tests
# unittest.main()

''''''''''''''''''''''''''''''''''''''
# your code below:
import unittest


def get_nearest_exit(row_number):
  if row_number < 15:
    location = 'front'
  elif row_number < 30:
    location = 'middle'
  else:
    location = 'back'
  return location

class NearestExitTests(unittest.TestCase):

# Write your code below:
  def test_row_1(self):
    # assert get_nearest_exit(1) == 'front', 'The nearest exit to row 1 is in the front!'
    self.assertEqual(get_nearest_exit(1), 'front', 'The nearest exit to row 1 is in the front!')


  def test_row_20(self):
    # assert get_nearest_exit(20) == 'middle', 'The nearest exit to row 20 is in the middle!'
    self.assertEqual(get_nearest_exit(20), 'middle', 'The nearest exit to row 20 is in the middle!')

  def test_row_40(self):
    # assert get_nearest_exit(40) == 'back', 'The nearest exit to row 40 is in the back!'
    self.assertEqual(get_nearest_exit(40), 'back', 'The nearest exit to row 40 is in the back!')

# test_row_1()
# test_row_20()
# test_row_40()

# unittest.main()

"""
    Assert Methods I: Equality and Membership

        assertEqual:
            The assertEqual() method takes two values as arguments and checks that they are equal. 
            If they are not, the test fails.

            self.assertEqual(value1, value2)

        assertIn: 
            The assertIn() method takes two arguments. It checks that the first argument is found in the second argument, which should be a container. 
            If it is not found in the container, the test fails.

            self.assertIn(value, container)

        assertTrue: 
            The assertTrue() method takes a single argument and checks that the argument evaluates to True. 
            If it does not evaluate to True, the test fails.

            self.assertTrue(value)

        The equivalent assert statements would be the following:

            Method	                        Equivalent
            self.assertEqual(2, 5)	        assert 2 == 5
            self.assertIn(5, [1, 2, 3])	    assert 5 in [1, 2, 3]
            self.assertTrue(0)	            assert bool(0) is True

"""
print("\n ***** Assert Methods I: Equality and Membership *****")
print("Uncomment unittest.main() to run\n")

import unittest
import entertainment_Exceptions as entertainment

# Write your code below: 
class EntertainmentSystemTests(unittest.TestCase):

  def test_movie_license(self):
    daily_movie = entertainment.get_daily_movie()
    licensed_movies = entertainment.get_licensed_movies()
    self.assertIn(daily_movie, licensed_movies)



  def test_wifi_status(self):
    wifi_enabled = entertainment.get_wifi_status()
    self.assertTrue(wifi_enabled)


# unittest.main()

"""
    Assert Methods II: Quantitative Methods

    assertLess: 
        The assertLess() method takes two arguments and checks that the first argument 
        is less than the second one. If it is not, the test will fail.

        self.assertLess(value1, value2)

    assertAlmostEqual: 
        The assertAlmostEqual() method takes two arguments and checks that their difference, 
        when rounded to 7 decimal places, is 0. In other words, if they are almost equal. 
        If the values are not close enough to equality, the test will fail.

        self.assertAlmostEqual(value1, value2)

    The equivalent assert statements would be the following:

        Method	                                Equivalent
        self.assertLess(2, 5)	                assert 2 < 5
        self.assertAlmostEqual(.22, .225)	    assert round(.22 - .225, 7) == 0
"""
print("\n ***** Assert Methods II: Quantitative Methods *****")
print("Uncomment unittest.main() to run\n")

import unittest
import entertainment_Exceptions_2 as entertainment2

class EntertainmentSystemTests(unittest.TestCase):

  def test_movie_license(self):
    daily_movie = entertainment2.get_daily_movie()
    licensed_movies = entertainment2.get_licensed_movies()
    self.assertIn(daily_movie, licensed_movies)

  def test_wifi_status(self):
    wifi_enabled = entertainment2.get_wifi_status()
    self.assertTrue(wifi_enabled)

  # Checkpoint 1
  def test_maximum_display_brightness(self):
    brightness = entertainment2.get_maximum_display_brightness()
    self.assertAlmostEqual(brightness, 400)

  # Checkpoint 2
  def test_device_temperature(self):
    device_temp = entertainment2.get_device_temp()
    self.assertLess(device_temp, 35)
    


#unittest.main()
