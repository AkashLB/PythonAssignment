def chkPerfect(iNo):
    iSum = 0
    for i in range(1, iNo):
        if(iNo % i == 0):
            iSum += i

    if(iSum == iNo):
        return True
    else:
        return False

def main():
    iNo = int(input("Enter a number to check if it is perfect: "))
    iRet = chkPerfect(iNo)

    if(iRet == True):
        print("The Given number",iNo ,"is a Perfect number")
    else:
        print("The Given number",iNo ,"is not a Perfect number")

if(__name__ == "__main__"):
    main()