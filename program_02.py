from functools import reduce

numbers = [2, 13, 14, 25]
multiply = lambda a, b: a * b
product = reduce(multiply, numbers)


print("The product of all numbers in the list is:", product)
