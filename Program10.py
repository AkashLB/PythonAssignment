def OddNumbers(iValue):
    iResult = 0
    for i in range(1, iValue + 1):
        if(i % 2 != 0):
            print(i," ",end="")
    print()
def main():
    iNo = int(input("Enter  number: "))
    OddNumbers(iNo)

if(__name__ == "__main__"):
    main()