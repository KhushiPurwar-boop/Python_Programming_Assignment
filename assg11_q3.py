def main():
    No = int(input("Enter a number: "))

    Sum = 0
    No = abs(No)

    while No > 0:
        Digit = No % 10
        Sum = Sum + Digit
        No = No // 10

    print("Sum of digits:", Sum)

if __name__ == "__main__":
    main()