#Que 2)--> WAP which accepts one number and prints count of digits in that number.
def counter(number):
    No = 0
    
    while number > 0:
        number = number // 10
        No = No + 1
    return No



def main():
    number = int(input("Enter the number: "))

    Ans = counter(number)

    print("count of digits:", Ans)

   


if __name__ == "__main__":
    main()