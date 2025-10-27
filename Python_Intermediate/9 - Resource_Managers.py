
"""
    Class Based Context Managers

    __enter__  method

    __exit__   method

"""

class ContextManager:
  def __init__(self):
    print('Initializing class...')
 
  def __enter__(self):
    print('Entering context...')
 
  def __exit__(self, *exc):
    print('Exiting context...')

with ContextManager() as cm:
  print('Code inside with statement')

# Output =>

# Initializing class...         # __init__
# Entering context...           # __enter__
# Code inside with statement    # print()
# Exiting context...            # __exit__


''''''''''''''''''''''''''''''''''''''

class PoemFiles:
  # Checkpoint 1
  def __init__(self):
    print('Creating Poems!')
  
  # Checkpoint 2
  def __enter__(self):
    print('Opening poem file')
  
  # Checkpoint 3
  def __exit__(self, *exc):
    print('Closing poem file')

# Checkpoint 4
with PoemFiles() as manager:
  print('Hope is the thing with feathers')

#Output =>
# Creating Poems!
# Opening poem file
# Hope is the thing with feathers
# Closing poem file

''''''''''''''''''''''''

class PoemFiles:

  def __init__(self, poem_file, mode):
    print('Starting up a poem context manager')
    self.file = poem_file
    self.mode = mode

  def __enter__(self):
    print('Opening poem file')
    self.opened_poem_file = open(self.file, self.mode)
    return self.opened_poem_file
  
  def __exit__(self, *exc):
    print('Closing poem file')
    self.opened_poem_file.close()


with PoemFiles('poem.txt', 'w') as open_poem_file:
   open_poem_file.write('Hope is the thing with feathers')

# Output =>
# Starting up a poem context manager
# Opening poem file
# Closing poem file