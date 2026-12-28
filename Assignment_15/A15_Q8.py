#Q-8-->Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers
#divisible by both 3 and 5

DivisibleNum = lambda No : No % 3 == 0 and No % 5 == 0

def main():
    Data = [11,25,35,24,15,64,97,88,30,110]
    print("Input Data: ", Data)

    Fdata = list(filter(DivisibleNum, Data))
    print("Data After filter: ", Fdata)


if __name__ == "__main__":
    main()
