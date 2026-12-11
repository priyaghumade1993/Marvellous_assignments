# Q-02-->what is the diff between 
# a = 10
# b=10

# and
# a=[10]
# b=[10], explain using id() function.

a=[10]
b=[10]
print(id(a))
print(id(b))  #both a and b are immutable i.e int, hence points to same memory address

a=10
b=10
print(id(a))
print(id(b))   #both a and b are mutable i.e list, so seperate memory allocated for each variable
