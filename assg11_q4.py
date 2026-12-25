def main():
    No = int(input("Enter a number: "))

    Reverse = 0
    Sign = -1 if No < 0 else 1
    No = abs(No)

    while No > 0:
        Digit = No % 10
        Reverse = Reverse * 10 + Digit
        No = No // 10

    print("Reverse:", Reverse * Sign)

if __name__ == "__main__":
    main()