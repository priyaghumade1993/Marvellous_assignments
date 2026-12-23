#Q2-->Write a program which contains one function chkGreater() that accepts two numbers and prints the greater number.

def chkGreater(num1, num2):

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    if num1 > num2:
        print(num1,"is greater number")
    else:
        print(num2,"is greater number")

chkGreater(10, 20)




