Cube = lambda x: x * x * x

def main():
    iNo = int(input("Enter a number: "))
    result = Cube(iNo)
    print(f"The cube of {iNo} is: {result}")

if __name__ == "__main__":
    main()