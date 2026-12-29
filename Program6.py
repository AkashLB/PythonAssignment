Odd = lambda a: a % 2 != 0

def main():
    result = False
    iNo1 = int(input("Enter first number: "))
    
    result = Odd(iNo1)
    if result:
        print(f"The number {iNo1} is odd: ")
    else:
        print(f"The number {iNo1} is not odd:")

if __name__ == "__main__":
    main()