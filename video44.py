# Topic: How importing works in Python
# In Python, you can import modules and packages to use their functions, classes, and variables

import math
result= math.sqrt(16)
print(result)
result3=math.floor(3.7777)
print(result3)

from math import pow,pi
result2=pow(2,3)
print(result2)
print(pi)

from pandas import * 
# This imports all functions, classes, and variables from the pandas module into the current namespace. 
# However, using wildcard imports is generally discouraged as it can lead to confusion and potential 
# conflicts with existing names in your code.

import math as m
result4=m.ceil(3.2)
print(result4)

# dir function can be used to list all the attributes and methods of a module or object.
print(dir(math))
print(math.nan)  # This will print 'nan', which stands for "Not a Number" and is used to represent undefined or unrepresentable values in floating-point calculations.
print(type(math.nan))  # This will print <class 'float'>, indicating that 'nan' is of type float.

#impoting from another file, here we are importing the function welcome and variable harry from video44b.py file
from video44b import welcome,harry
welcome()
print(harry)





