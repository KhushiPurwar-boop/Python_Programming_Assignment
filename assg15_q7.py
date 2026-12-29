words = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

result = lambda x: list(filter(lambda s: len(s) > 5, x))

print("Strings:", result(words))