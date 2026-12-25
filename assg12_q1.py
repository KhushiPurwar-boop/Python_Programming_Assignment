def main():
    Ch = input("Enter a character: ")

    if Ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()