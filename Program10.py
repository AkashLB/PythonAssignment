Largest = lambda a , b , c : a if a > b and a > c else (b if b > c else c)

def main():
    
    iNo1 = int(input("Enter first number: "))
    iNo2 = int(input("Enter second number: "))
    iNo3 = int(input("Enter third number: "))

    result = Largest(iNo1, iNo2, iNo3)
    print(f"The largest of {iNo1}, {iNo2}, and {iNo3} is: {result}")

if __name__ == "__main__":
    main()