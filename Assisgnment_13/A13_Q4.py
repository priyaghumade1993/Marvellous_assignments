#Q 4-->WAP which accepts one number and prints binary equivalent.

def binary(number):
    result = 0
    place = 1

    while number > 0:
        digit = number % 2
        result = result + (digit * place)
        place = place * 10
        number = number // 2

        return result


def main():
    number = int(input("Enter a number: "))

    Ans = binary(number)
    print("Bainary Equivalent:", Ans)
if __name__ == "__main__":
    main()