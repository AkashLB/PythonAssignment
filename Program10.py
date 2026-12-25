def startFromN(iNo):
    for i in range(iNo, 0, -1):
        print(i, end=" ")
    print()

def main():
    iNo = int(input("Enter a number to print from N to 1 : "))
    startFromN(iNo)

if(__name__ == "__main__"):
    main()