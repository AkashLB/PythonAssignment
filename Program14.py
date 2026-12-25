def binaryEquivalent(iNo):
    iBinary = 0
    iCnt = 1
    while(iNo != 0):
        iDigit = iNo % 2
        iBinary += (iDigit * iCnt)
        iNo = int(iNo / 2)
        iCnt *= 10

    return iBinary

def main():
    iNo = int(input("Enter a number to convert into binary : "))
    iRet = binaryEquivalent(iNo)
    print("The Binary equivalent of", iNo, "is", iRet)

if(__name__ == "__main__"):
    main()
    
