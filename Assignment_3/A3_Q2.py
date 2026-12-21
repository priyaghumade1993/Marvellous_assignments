#Que 2)-->what is the difference between function with parameter and function without paraneters, give one example of each.
#Function with parameters is a function used when function needs input values but does not produce output.
#it takes one or more inputs (i.e.parameters) when it is called. These parameters allow the function to perform operations based on the values provided.

def addition(a, b):
    sum = a + b
    print("Addition is:", sum)
    
   
addition(10,2)

#Function without parameters is a function that does not take any input values when it is called.
# It performs its operations based on predefined values or logic within the function itself.

def addition():
    a = 2
    b = 3
    sum = a+b
    print("addition is:", sum)

addition()

