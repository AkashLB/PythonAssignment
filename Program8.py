def Factorial(iValue):
    iResult = 1
    for i in range(1, iValue + 1):
        iResult = i * iResult
        
    return iResult
    print()
def main():
    iNo = int(input("Enter  number: "))
    
    iRet = Factorial(iNo)
    print("Factorial of number is: ", iRet)

if(__name__ == "__main__"):
    main()