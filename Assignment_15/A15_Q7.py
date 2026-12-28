#Q-7-->Write a lambda function using filter() which accepts a list of strings and returns a list of strings
#having length greater than 5.

GreaterLen = lambda A : len(A) > 5
    
       
def main():
    Data = ["1", "smallerthan", "Great", "read", "lambdafunction", "length"]
    print("input Data: ", Data)

    Fdata = list(filter(GreaterLen, Data))
    print("Data after filter: ", Fdata)


if __name__ == "__main__":
    main()