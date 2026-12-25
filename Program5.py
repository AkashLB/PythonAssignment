def Pallindrome(iNo):
    iReverse = 0
    iPallindrome = iNo

    while (iNo > 0):
        iDigit = iNo % 10
        iReverse = (iReverse * 10) + iDigit
        iNo = int(iNo / 10)

    if(iPallindrome == iReverse):
        return True
    else:
        return False

def main():
    iNo = int(input("Enter a number to check for Pallindrome : "))
    iRet = Pallindrome(iNo)
    if(iRet == True):
        print("The Given number", iNo, "is a Pallindrome number")
    else:
        print("The Given number", iNo, "is not a Pallindrome number")

if(__name__ == "__main__"):
    main()