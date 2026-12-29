numbers = [1, 2, 3, 4, 5]

square = lambda x: list(map(lambda n: n ** 2, x))

print("Squares:", square(numbers))