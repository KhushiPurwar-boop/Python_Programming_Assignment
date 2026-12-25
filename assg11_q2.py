def main():
    No = int(input("Enter a number: "))

    Count = 0
    No = abs(No)

    if No == 0:
        Count = 1
    else:
        while No > 0:
            Count = Count + 1
            No = No // 10

    print("Count of digits:", Count)

if __name__ == "__main__":
    main()