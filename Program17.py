
Minimum = lambda A : len(A) > 5 

def main():
    iValue = ["Akash", "Sagar", "Rohit", "Ramesh", "Suresh"]
    iRet = ""
    iRet =list(filter(Minimum, iValue))
        
    print("list of strings with length greater than 5 is:", iRet)
        
if(__name__ == "__main__"):
    main()