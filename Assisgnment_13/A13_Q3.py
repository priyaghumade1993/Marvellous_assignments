#Q3--> WAP which accepts one number and checks whether it is perfect number or not
#input -->6
#output --> perfect number

def perfect(number):
    sum = 0

    for i in range(1, number):
        if number % i == 0:
            sum = sum + i

    if sum == number:
        return True
    else:
        return False

def main():
    number = int(input("Enter a number: "))

    result = perfect(number)

    if result:
        print("Number is perfect")
    else:
        print("Number is not perfect")

if __name__ == "__main__":
    main()