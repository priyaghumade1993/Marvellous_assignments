#Que5-->what is the difference between print() and return.

#Print() is built-in function which is used to display the output on console which is standard output device.
# It does not return any value and returns None by default. It is used to display the output of a function or a program.

#Using print()

def add(a, b):
    print(a + b)

result = add(10, 20)

print(result)  #Output is 30 and None because the function add() does not have a return statement, so it implicitly returns None.



#using return statement.

def add(a, b):
    return a + b

result = add(10, 20)

print(result)  