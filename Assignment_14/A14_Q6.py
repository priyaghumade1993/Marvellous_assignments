#Q-6--> Write a lambda function which accepts one number and returns True if number is Odd otherwise False.

OddNum = lambda No : True if No % 2 != 0 else False
         
def main():
    No = int(input("Enter first number: "))
  
    Ans = OddNum(No)

    print("The number is : ", Ans)


if __name__ == "__main__":
    main()