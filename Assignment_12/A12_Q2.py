#WAP which accepts one number and prints its factors
#input-->12, output-->1 2 3 4 6 12

def factors(number):
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)
def main():
    number = int(input("enter the number: "))

    factors(number)

if __name__ == "__main__":
    main()