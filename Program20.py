from functools import reduce

CountEven = lambda A : A % 2 == 0

def main():
    iValue = [1, 2, 3, 4, 5]
    iRet = []
    iRet = list(filter(CountEven, iValue))
    lenRet = len(iRet)
    print("Count of even numbers are:", lenRet)

        
if(__name__ == "__main__"):
    main()