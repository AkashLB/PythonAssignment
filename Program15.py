def DisplayGrade(iMarks):
    if iMarks >= 75:
        print("Distinction")

    elif iMarks >= 60:
        print("First Class")

    elif iMarks >= 50:
        print("Second Class")

    else:
        print("Fail")

def main():
    iMarks = int(input("Enter the marks to display grade : "))
    DisplayGrade(iMarks)

if(__name__ == "__main__"):
    main()