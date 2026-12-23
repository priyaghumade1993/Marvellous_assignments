#Q3-->Write a program which accepts one number and prints factorial of that number.

def factorial(number):
    No = 1
    for i in range(1, number + 1):
        No = No * i
    return No



def main():
    number = int(input("Enter a number: "))

    result = factorial(number)
    print("Factorial of : ", result)


if __name__ == "__main__":
    main()