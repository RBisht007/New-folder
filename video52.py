# Topic : lambda function in python

# A lambda function is a small anonymous function without a name and is defined using the lambda keyword.

# Syntax: lambda arguments: expression

# Example 1: A simple lambda function that adds two numbers
add = lambda x, y: x + y
print(add(5, 3))  # Output: 8

# Example 2: A lambda function that squares a number
square = lambda x: x ** 2
print(square(4))  # Output: 16

# Example 5: Passing a lambda function as an argument to another function
def apply_function(func, value):
    return func(value) + 6

cube= lambda x: x ** 3
result = apply_function(cube, 3)
print(result)  # Output: 33 (3^3 + 6 = 27 + 6 = 33)


