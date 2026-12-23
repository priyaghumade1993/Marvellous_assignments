#Q1-->Write a program which accepts one number and prints multiplication table of that number.
def main():
    number = int(input("Enter the number:"))

    for i in range(1, 11):
        #print(number,"*", i,"=", number*i)
        print(number*i)
       

if __name__ == "__main__":
    main()

