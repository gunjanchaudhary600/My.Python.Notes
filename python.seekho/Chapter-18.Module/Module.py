# Modules in python
# single py file

# create a module mymodule.py file 
# use mymodule file

# import mymodule
# import mymodule.say_hello("Gunjan")
# mymodule.say_bye("Zoo")

# import/use specific part of code
from mymodule import person1
print(person1['age'])

# package: collection modules/py files + __init__
# library: collection of modules and packages
# in built
import math
A = 16
print(math.sqrt(A))

# import specific function from lib
from math import factorial
B = 4
print(factorial(B))

# installed new modules/lib
# pip install<library_name>
# import numpy as np
