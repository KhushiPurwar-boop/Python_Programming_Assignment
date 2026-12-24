def Factorial(No):
    Result = 1

    for i in range(1, No + 1):
        Result = Result * i

    return Result

def main():
    Value = int(input("Enter a number: "))

    Ret = Factorial(Value)
    print("Factorial is:", Ret)

if __name__ == "__main__":
    main()