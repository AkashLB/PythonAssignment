from functools import reduce

Addition = lambda A,B : A+B

def main():
    iValue = [1, 2, 3, 4, 5]
    iRet = []
    iRet = reduce(Addition, iValue)
        
    print("Sum of numbers are:", iRet)
        
if(__name__ == "__main__"):
    main()