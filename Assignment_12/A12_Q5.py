#Q 5-->WAP which accepts one number and prints that many numbers in reverse order.

def Display(number):
    for i in range(number, 0, -1):
        print(i)

def main():
    number = int(input("Enter a number: "))

    Display(number)

if __name__ == "__main__":
    main()