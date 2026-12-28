#Q-10-->Write a lambda function which accepts three numbers and returns largest number.

Largest = lambda A,B,C: A if A > B and A > C else (B if B > A  and B > C else  C)

def main():
    No1 = int(input("enter first number: "))
    No2 = int(input("enter second number: "))
    No3 = int(input("enter third number: "))

    Ans = Largest(No1, No2, No3)

    print("The largest number is : ", Ans)

if __name__ == "__main__":
    main()