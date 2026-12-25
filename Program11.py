def areaOfRect(length, breadth):
    area = length * breadth
    return area

def main():
    length = float(input("Enter the length of rectangle : "))
    breadth = float(input("Enter the breadth of rectangle : "))
    area = areaOfRect(length, breadth)
    print("Area of rectangle is : ", area)

if(__name__ == "__main__"):
    main()  