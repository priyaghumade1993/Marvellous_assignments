#write a program to display
#1)Data Type
#2)Memory Address
#3)Size in bytes of a variable entered by the user.

a = input("Enter the value:")


print("Data type:", type(a))
print("Memory address:", id(a))
print("Size in bytes:", len(a))
print("Size in bytes:", len(a.encode('utf-8')))


