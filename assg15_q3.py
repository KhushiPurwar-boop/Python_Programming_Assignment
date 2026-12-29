numbers = [1, 2, 3, 4, 5, 6, 7, 8]

odd = lambda x: list(filter(lambda n: n % 2 != 0, x))

print("Odd numbers:", odd(numbers))