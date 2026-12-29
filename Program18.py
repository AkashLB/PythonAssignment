
Divisible = lambda A: A % 5 == 0 and A % 3 == 0

def main():
    iValue = [10, 12 , 15, 40, 18, 30, 70]
    iRet = 0
    iRet = list(filter(Divisible, iValue))
        
    print("Numbers divisible by both 5 and 3 is:", iRet)
        
if(__name__ == "__main__"):
    main()