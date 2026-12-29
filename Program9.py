Multiply = lambda a , b: a * b

def main():
    
    iNo1 = int(input("Enter first number: "))
    iNo2 = int(input("Enter second number: "))
    
    result = Multiply(iNo1, iNo2)
    print(f"The multiplication of {iNo1} and {iNo2} is: {result}")

if __name__ == "__main__":
    main()