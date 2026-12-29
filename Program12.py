Even = lambda x: x % 2 == 0

def main():
    iValue = [1, 2, 3, 4, 5]
    iRet = []
    iRet = list(filter(Even, iValue))
        
    print("Even numbers are:", iRet)
        
if(__name__ == "__main__"):
    main()