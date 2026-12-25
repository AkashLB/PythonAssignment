def areaOfCircle(radius):
    pi = 3.14
    area = pi * radius * radius
    return area

def main():
    radius = float(input("Enter the radius of circle : "))
    area = areaOfCircle(radius)
    print("Area of circle is : ", area)

if(__name__ == "__main__"): 
    main()