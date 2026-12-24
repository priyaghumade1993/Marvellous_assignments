#Q 2--> WAP which accepts radius of circle and prints area of circle.

def area(radius):
    result = 3.14 * radius * radius

    return result

def main():

    radius =float(input("Enter radius of circle: "))
    Ans = area(radius)

    print("Area of circle: ", Ans)

if __name__ == "__main__":
    main()