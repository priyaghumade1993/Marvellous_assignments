#Q 4-->WAP which accepts one number and prints that many number starting from 1.

def Display(number):
    for i in range (1, number + 1):
        print(i)

def main():
    number = int(input("enter a number: "))

    Display(number)

if __name__ == "__main__":
    main()