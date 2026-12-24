#Q 3-->WAP which accepts two numbers and prints addition, subtraction, multiplication and division.

def arithmatic(num1, num2):
    print("addition", num1 + num2)
    print("Subtraction", num1 - num2)
    print("Multiplication", num1 * num2)

    if num2 != 0:
        print("Division", num1/num2)
    else:
        print("Division is not possible")

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    arithmatic(num1, num2)

if __name__ == "__main__":
    main()



