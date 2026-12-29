Square = lambda x: x * x

def main():
    iValue = [1, 2, 3, 4, 5]
    iRet = []
    iRet = list(map(Square, iValue))
        
    print("Square of numbers are:", iRet)
        
if(__name__ == "__main__"):
    main()