"""
  Physics Class
  
"""

## TASK 1 - TEMPERATURE CONVERTION

#Convert temperature from Fahrenheit to Celcius
def f_to_c(f_temp):
  c_temp = (f_temp - 32) * 5/9
  return c_temp

# Fahrenheit:100 to Celcius
f100_in_celcius = f_to_c(100)
print("Celcius:", round(f100_in_celcius, 2))

# Convert from Celcius to Fahrenheit
def c_to_f (c_temp):
  f_temp = c_temp * (9/5) + 32
  return f_temp

# Celcius:0 to Fahrenheit
c0_in_fahrenheit = c_to_f(0)
print("Fahrenheit:", c0_in_fahrenheit)


## TASK 2 - FORCE, ENERGY & WORK
train_mass = 22680
train_acceleration = 10
train_distance = 100
bomb_mass = 1

# Force
def get_force(mass,acceleration):
  return mass * acceleration

train_force = get_force(train_mass, train_acceleration)
print("Train force:", train_force)
print("The GE train supplies " + str(train_force) + " Newtons of force.")

# Energy
def get_energy(mass, c = 3 * 10**8):
  return mass * c

bomb_energy = get_energy(bomb_mass)
print("A 1kg bomb supplies " + str(bomb_energy)+ " Joules.")

# Work
def get_work(mass, acceleration, distance):
  work = get_force(mass, acceleration) * distance
  return work

train_work = get_work(train_mass, train_acceleration, train_distance)
print(
  "The GE train does " + str(train_work) + " Joules of work over " + 
  str(train_distance)+" meters."
  )


