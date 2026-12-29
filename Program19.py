from functools import reduce

Multiplication = lambda A,B : A * B

def main():
    iValue = [1, 2, 3, 4, 5]
    iRet = []
    iRet = reduce(Multiplication, iValue)
        
    print("Product of numbers are:", iRet)
        
if(__name__ == "__main__"):
    main()