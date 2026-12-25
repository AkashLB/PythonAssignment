def primecheck(iValue):
    iCnt = 0
    for i in range(2, int(iValue / 2) + 1):
        if(iValue % i == 0):
            iCnt += 1
            break

    if(iCnt == 0):
        return True
    else:
        return False

def main():
    iNo = int(input("Enter a number to check if it is prime: "))
    iRet = primecheck(iNo)

    if(iRet == True):
        print("The Given number",iNo ,"is a Prime number")
    else:
        print("The Given number",iNo ,"is not a Prime number")



if(__name__ == "__main__"):
    main()