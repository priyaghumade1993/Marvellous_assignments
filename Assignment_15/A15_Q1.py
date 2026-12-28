#Q-1-->write a lambda function using map() which accepts a list of numbers and returns a list of square of each number.

SqrNum = lambda No: No**2

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]

    print("input data", Data)

    MData = list(map(SqrNum,Data))

    print("Data After Mapping:", MData)

if __name__ == "__main__":
    main()