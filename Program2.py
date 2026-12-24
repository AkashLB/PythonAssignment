def chkGreater(iValue1, iValue2):
    if(iValue1 > iValue2):
        return iValue1
    else:
        return iValue2


def main():
    iNo1 = int(input("Enter first number: "))
    iNo2 = int(input("Enter second number: "))

    iRet = chkGreater(iNo1, iNo2)
    print("Greater number is: ", iRet)

if(__name__ == "__main__"):
    main()