#Que 3-->WAP which accepts one number and prints sum of digits.
def Digit_sum(number):
    sum = 0
    while number > 0 :
       digit= number % 10 
       number = number // 10
       sum = sum + digit
    return sum
     



def main():
    number = int (input("Enter the number: "))
    Ans = Digit_sum(number)

    print("Sum of digits: ", Ans)


if __name__ == "__main__":
    main()