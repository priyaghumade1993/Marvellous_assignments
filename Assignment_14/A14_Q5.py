#q-5-->Write a lambda function which accepts one number and returns True if number is even otherwise false.
 
EvenNum = lambda No: True if No % 2 == 0 else False


def main():
    Number =int(input("enter the number: "))

    Ans = EvenNum(Number)

    print("The the number is :", Ans)


if __name__ == "__main__":
    main()