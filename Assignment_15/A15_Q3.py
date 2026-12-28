#Q-3-->Write a lambda function using filter() which accepts list of numbers and returns a list of odd numbers.

OddNum = lambda No:  No % 2 != 0
 

def main():
    Data = [1,2,3,4,5,6,7,8,9,10]
    print("input Data: ", Data)

    FData = list(filter(OddNum, Data))
    print("Data After filter: ", FData)


if __name__ == "__main__":
    main()