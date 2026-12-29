from functools import reduce

Maximum = lambda A,B: A if(A > B ) else B

def main():
    iValue = [1, 2, 3, 4, 5]
    iRet = 0
    iRet = reduce(Maximum, iValue)
        
    print("Maximum of numbers is:", iRet)
        
if(__name__ == "__main__"):
    main()