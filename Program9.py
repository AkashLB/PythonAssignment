def startFromOne(iNo):
    for i in range(1, iNo + 1):
        print(i, end=" ")
    print()

def main():
    iNo = int(input("Enter a number to print from 1 to N : "))
    startFromOne(iNo)

if(__name__ == "__main__"):
    main()