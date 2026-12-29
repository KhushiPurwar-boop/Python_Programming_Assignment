numbers = [5, 10, 15, 20, 30, 45, 60]

result = lambda x: list(filter(lambda n: n % 3 == 0 and n % 5 == 0, x))

print("Numbers:", result(numbers))