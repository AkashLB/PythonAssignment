def factor(iNo):
    iCnt = 0
    for i in range(1, iNo + 1):
        if(iNo % i == 0):
            print(i, end=" ")
        
    print()

def main():
    iNo = int(input("Enter a number to count factors : "))
    factor(iNo)
    
if(__name__ == "__main__"):
    main()