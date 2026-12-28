#Q-4--> Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.
from functools import reduce

def Addition(A,B):
    return A+B


def main():
    Data = [1,2,3,4,5]
    print("Input Data: ", Data)

    RData = reduce(Addition, Data)
    print("Reduced Data: ", RData)


if __name__ == "__main__":
    main()