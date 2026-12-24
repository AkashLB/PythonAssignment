def Cube(iValue):
    iResult = iValue * iValue * iValue
    return iResult
    

def main():
    iNo = int(input("Enter  number: "))
    
    iRet = Cube(iNo)
    print("Cube of the number is: ", iRet)

if(__name__ == "__main__"):
    main()