from functools import reduce

numbers = [10, 20, 30, 40, 50]

minimum = lambda x: reduce(lambda a, b: a if a < b else b, x)

print("Minimum:", minimum(numbers))