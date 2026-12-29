from functools import reduce

Minimum = lambda A,B: A if(A < B ) else B

def main():
    iValue = [3, 2 , 1, 4, 5]
    iRet = 0
    iRet = reduce(Minimum, iValue)
        
    print("Minimum of numbers is:", iRet)
        
if(__name__ == "__main__"):
    main()