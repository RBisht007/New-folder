# Topic : 'is' Vs '==' in Python
# The 'is' operator checks for object identity, meaning it checks whether two variables point to the same object in memory.
# The '==' operator checks for value equality, meaning it checks whether the values of two variables
# are the same, regardless of whether they are the same object in memory.

# Example 1: Using 'is' operator
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a is b)  # Output: False (different objects in memory)
print(a is c)  # Output: True (same object in memory)

# Example 2: Using '==' operator
print(a == b)  # Output: True (same values)

# Example 3: Using 'is' and '==' with immutable types
x = 10
y = 10
print(x is y)  # Output: True (same object in memory for small integers)
print(x == y)  # Output: True (same values)

#Example 4: Tuple case
t1 = (1, 2, 3)
t2 = (1, 2, 3)
print(t1 is t2)  # Output: False (different objects in memory)
print(t1 == t2)  # Output: True (same values)

#Example 5: List case
l1 = [1, 2, 3]
l2 = [1, 2, 3]
print(l1 is l2)  # Output: False (different objects in memory)
print(l1 == l2)  # Output: True (same values)



