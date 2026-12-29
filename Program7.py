Divisible = lambda a: a % 5 == 0

def main():
    result = False
    iNo1 = int(input("Enter first number: "))
    
    result = Divisible(iNo1)
    if result:
        print(f"The number {iNo1} is divisible by 5: ")
    else:
        print(f"The number {iNo1} is not divisible by 5:")

if __name__ == "__main__":
    main()