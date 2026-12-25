def sumOfDigits(iNo):
    iSum = 0
    while(iNo != 0):
        iSum += (iNo % 10)
        iNo = int(iNo / 10)

    return iSum

def main():
    iNo = int(input("Enter a number to Sum digits : "))
    iRet = sumOfDigits(iNo)
    print("The sum of digits in", iNo, "is", iRet)

if(__name__ == "__main__"):
    main()