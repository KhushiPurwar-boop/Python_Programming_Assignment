from functools import reduce

numbers = [1, 2, 3, 4, 5]

addition = lambda x: reduce(lambda a, b: a + b, x, 0)

print("Addition:", addition(numbers))