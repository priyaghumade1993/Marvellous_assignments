#Q2-->Write a lambda function which accepts one number and returns cube of that number.

NumCube = lambda No: No**3


def main():

    Result = int(input("Enter the number: "))

    Ans = NumCube(Result)

    print("The cube of the number is : ", Ans)    

if __name__ == "__main__":
    main()