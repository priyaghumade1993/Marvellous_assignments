#Q2-->Write a program which accepts one number and print sum of first N natural numbers.

def Sum_Natural_numbers(number):
    total = 0

    for i in range(1, number+1):
        total = total + i
    return total



def main():
    number = int(input("enter the number: "))

    result = Sum_Natural_numbers(number)
    print("Sume of natural numbers is :", result)



if __name__ == "__main__":
    main()