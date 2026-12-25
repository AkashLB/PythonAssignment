def printReverse(iNo):
    iReverse = 0

    while (iNo > 0):
        iDigit = iNo % 10
        iReverse = (iReverse * 10) + iDigit
        iNo = int(iNo / 10)

    return iReverse

def main():
    iNo = int(input("Enter a number to reverse digits : "))
    iRet = printReverse(iNo)
    print("The reversed number is", iRet)

if(__name__ == "__main__"):
    main()