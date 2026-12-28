#Q-6--> Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.
from functools import reduce
def MinNumber(a, b):
    if a < b:
        return a
    else:
        return b


def main():
    Data = [88,1,2,-3,21,44,22,11,1]
    print("Input Data: ", Data)

    Rdata = reduce(MinNumber, Data)
    print("Reduced Data: ", Rdata)

if __name__ == "__main__":
    main()