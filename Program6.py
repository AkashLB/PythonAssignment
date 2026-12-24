def Table(iValue):
    iResult = 1
    for i in range(1, 11):
        iResult = iValue * i
        print(iResult," ",end="")

    print()
def main():
    iNo = int(input("Enter  number: "))
    
    Table(iNo)

if(__name__ == "__main__"):
    main()