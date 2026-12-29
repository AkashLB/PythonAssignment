Even = lambda a: a % 2 == 0

def main():
    result = False
    iNo1 = int(input("Enter first number: "))
    
    result = Even(iNo1)
    if result:
        print(f"The number {iNo1} is even: ")
    else:
        print(f"The number {iNo1} is not even:")

if __name__ == "__main__":
    main()