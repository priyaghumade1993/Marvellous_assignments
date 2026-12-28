#Q-5--> Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.
from functools import reduce
MaxElement = lambda a,b: a if a > b else b

def main():
    Data =[23,1,4,56,73,88,9,3,24,6]
    print("Input Data: ", Data)

    Rdata = reduce(MaxElement, Data)
    print("Reduced Data: ", Rdata)


if __name__ == "__main__":
    main()