#Q-9-->Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

ProductElement = lambda No1, No2 : No1 * No2
   
def main():
    Data = [2,4]
    print("Input Data: ", Data)

    Rdata = reduce(ProductElement, Data)
    print("Reduced Data-Product of all elements is : ", Rdata)

if __name__ == "__main__":
    main()