def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Addition = No1 + No2
    Subtraction = No1 - No2
    Multiplication = No1 * No2

    print("Addition:", Addition)
    print("Subtraction:", Subtraction)
    print("Multiplication:", Multiplication)

    if No2 != 0:
        Division = No1 / No2
        print("Division:", Division)
    else:
        print("Division not possible")

if __name__ == "__main__":
    main()