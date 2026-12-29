from functools import reduce

numbers = [1, 2, 3, 4, 5]

product = lambda x: reduce(lambda a, b: a * b, x, 1)

print("Product:", product(numbers))