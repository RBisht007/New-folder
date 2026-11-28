# Map , filter and Reduce are built-in functions in Python that allow you to process
#  and transform data in a functional programming style.

#Note 1: The map() function applies a given function to each item of an iterable 
# (e.g., list, tuple) and returns a map object (an iterator) containing the results. 
# It takes two arguments: the function to apply and the iterable to process.

from functools import reduce # to use reduce() function we need to import it from functools module


list1 = [1, 2, 3, 4, 5]
# Using map() to square each element in the list
square=lambda x: x ** 2
squared_list = list(map(square, list1))

print(squared_list)  # Output: [1, 4, 9, 16, 25]

#Note 2: The filter() function constructs an iterator from elements of an iterable for which a function returns true.
is_even = lambda x: x % 2 == 0
even_list = list(filter(is_even, list1))
print(even_list)  # Output: [2, 4]

#Note 3: The reduce() function is used to apply a rolling computation to sequential pairs of values in an iterable.
# It is part of the functools module, so you need to import it before using it.

numbers = [1, 2, 3, 4, 5]
# Using reduce() to calculate the product of all elements in the list.
product = reduce(lambda x, y: x * y, numbers)
print(product)  # Output: 120 (1*2*3*4*5 = 120)

