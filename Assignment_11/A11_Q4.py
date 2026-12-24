#Q 4): WAP which accepts one number and prints reverse of that number.
def reverse_num(number):
    reverse = 0
    
    while number > 0:
        digit = number % 10
        reverse = reverse * 10 + digit
        number = number // 10

    return reverse


def main():
    number = int(input("Enter the number: "))

    Ans = reverse_num(number)
    print("Reverse of the number is :", Ans)


if __name__ == "__main__":
    main()