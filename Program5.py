def Divisible(iValue):
    if((iValue % 3 == 0) and (iValue % 5 == 0)):
        return True
    else:
        return False    

def main():
    iNo = int(input("Enter  number: "))
    
    iRet = Divisible(iNo)
    if(iRet == True):
        print("Number",iNo,"is divisible by 3 and 5: ")
    else:
        print("Number",iNo,"is not divisible by 3 and 5: ")

if(__name__ == "__main__"):
    main()