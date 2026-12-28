#Q-1-->Write a lambda function which accepts one number and returns square of that number.
SqrNum = lambda No: No*No
    
def main():
    Number = int(input("Enter the number: "))

    result = SqrNum(Number)
    print("Square of the number is : ", result)


if __name__ == "__main__":
    main()