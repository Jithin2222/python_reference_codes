# import math
# import time

# print(math.sqrt(144))
# print(math.pi)
# print(math.e)
# print(math.pow(2,3))

import random
import string


print(random.randint(1,100))
random_letter = random.choice(string.ascii_letters)
print(random_letter)
print(random.choice(string.ascii_lowercase))
print(random.choice(string.ascii_uppercase))

list_items = ["laptop","mobile","headphone"]
print(random.choices(list_items, k=2))

import datetime

current_date = datetime.datetime.now()
print(current_date)



from math import sqrt,pi

print(sqrt(225))
print(pi)


import datetime as dt
print(dt.datetime.now())


#The sys module in Python provides access to system-specific parameters and functions. It allows you to interact closely with the Python interpreter — for example, to handle command-line arguments, manage standard input/output, exit the program, or access environment details.
import sys
print(sys.path)
print(sys.argv)
print(sys.platform)
print(sys.version)
# print(sys.exit())  # this will exit the program
# print("heloo world")  # this will not be printed

# pip install - used to install external packages in python
'''
The pip in Python stands for “Pip Installs Packages” (or “Pip Installs Python” ).
It’s the package manager for Python — used to install, upgrade, and manage external libraries (modules) that are not included in the Python standard library.
'''

# pip install requests
import requests
url = requests.get('https://jsonplaceholder.typicode.com/users/1')
print(url.json())






