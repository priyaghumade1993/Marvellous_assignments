#Q--8-->write a lambda function which accepts two numbers and returns addition. 
Addition = lambda A, B : A + B

def main():
    No1 = int(input("Enter First number: "))
    No2 = int(input("Enter Second number: "))

    Ans = Addition(No1, No2)
    print("Addition of nubers are: ", Ans)

if __name__ == "__main__":
    main()