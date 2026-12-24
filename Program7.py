def SumofNumbers(iValue):
    iResult = 0
    for i in range(1, iValue + 1):
        iResult = i + iResult
        
    return iResult
    print()
def main():
    iNo = int(input("Enter  number: "))
    
    iRet = SumofNumbers(iNo)
    print("Sum of numbers is: ", iRet)

if(__name__ == "__main__"):
    main()