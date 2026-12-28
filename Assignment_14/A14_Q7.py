#Q-7-->Write a lambda function which accepts one number and returns True if divisible by 5.

DivNum = lambda No : True if No % 5 == 0 else False
       
def main():
    Number = int(input("enter the number: "))

    Ans = DivNum(Number)

    print("The Number is divisible by 5 :", Ans)

if __name__ == "__main__":
    main()