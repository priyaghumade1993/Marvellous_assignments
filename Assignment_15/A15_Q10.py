#Q-10-->Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CountEven = lambda No: No % 2 == 0
    
def main():
    Data = [2,31,4,5,6,7,8,9]
    print("Input Data: ", Data)

    FData = list(filter(CountEven, Data))
    print("Data After Filter: ", FData)

    print("count of even numbers: ", len(FData))



if __name__ == "__main__":
    main()