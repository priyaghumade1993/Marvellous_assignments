#Que 1-->WAP which accepts one number and checks whether it is prime or not

def main():
    number = int(input("Enter a number : "))

    
    if number <=1:

        print("Number is not Prime:")
    else:
        for i in range(2, number):
            if number % i == 0:
                print("number is not prime")
                break
        else:
            print("number is prime")


if __name__ == "__main__":
    main()