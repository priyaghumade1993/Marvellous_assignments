#Q-9-->Write a lambda function which accepts two numbers and returns multiplication.
Multiplication = lambda A,B : A*B


def main():
    No1 = int(input("enter first number: "))
    No2 = int(input("Enter second number : "))

    Ans = Multiplication(No1, No2)

    print("Multiplication of numbers are: ", Ans)


if __name__ == "__main__":
    main()