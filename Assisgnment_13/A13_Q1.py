#Q 1--> WAP which accepts length and width of rectangle and prints area.

def Area(length, width):
    result = length * width
    return result


def main():
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))

    Ans = Area(length, width)

    print("Area of Rectangle is : ", Ans)

if __name__ == "__main__":
    main()
