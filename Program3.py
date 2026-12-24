def Square(iValue):
    iResult = iValue * iValue
    return iResult
    

def main():
    iNo = int(input("Enter  number: "))
    
    iRet = Square(iNo)
    print("Square of the number is: ", iRet)

if(__name__ == "__main__"):
    main()