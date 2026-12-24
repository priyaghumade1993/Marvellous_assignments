#Q 5)--> WAP which accepts one number and checks whether it is palindome or not.
def palindrome(number):
    original = number
    reverse = 0

    while number > 0:
        digit = number % 10
        reverse = (reverse*10) + digit
        number = number // 10

    if original == reverse:
        return True
    else:
        return False
    

def main():
    number =int(input("Enter the number: "))

    Ans  = palindrome(number)

    if Ans == True :
        print("Number is Palindrome")
    else:
        print("Number is not palindrome")


if __name__ == "__main__":
    main()