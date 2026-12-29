numbers = [1, 2, 3, 4, 5, 6, 7, 8]

count = lambda x: len(list(filter(lambda n: n % 2 == 0, x)))

print("Count of even numbers:", count(numbers))