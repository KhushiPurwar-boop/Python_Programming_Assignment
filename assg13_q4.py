def main():
    No = int(input("Enter a number: "))

    Binary = ""

    if No == 0:
        Binary = "0"
    else:
        while No > 0:
            Rem = No % 2
            Binary = str(Rem) + Binary
            No = No // 2

    print("Binary equivalent:", Binary)

if __name__ == "__main__":
    main()