#Que5--> Predict the output:

s = "python"
print(id(s))
s= s + "3"
print(id(s))

#The output of the code will be two different memory addresses.
#This is because strings in Python are immutable, meaning when it  concatenate "3" to the string "python", 
#a new string object is created in memory, and the variable `s` now points to this new object. The original string "python" remains unchanged in memory.
