#Q-3-->Write a lambda function which accepts two numbers and returns maximum number.

MaxNum = lambda No1,No2: No1 if No1 > No2 else  No2

def main():
    No1 = int(input("Enter the first number: "))
    No2 = int(input("enter the second number: "))

    Ans = MaxNum(No1,No2)

    print("The max number is : ", Ans)

  
if __name__ == "__main__":
    main()