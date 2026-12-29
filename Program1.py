square = lambda x: x * x

def main():
    iNo = int(input("Enter a number: "))
    result = square(iNo)
    print(f"The square of {iNo} is: {result}")

if __name__ == "__main__":
    main()