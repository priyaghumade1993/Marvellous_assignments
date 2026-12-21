#Que-->7)predict the output.
d={1: "one", 1: "ONE", 2: "two"}
print(d)
#why does it happen?
#the output of the code will be {1: 'ONE', 2: 'two'}. 
#This happens because dictionaries in Python cannot have duplicate keys.
# When you define a dictionary with duplicate keys, the last value assigned to that key will overwrite any previous values. 
#In this case, the key `1` is assigned the value `"one"` first, but then it is overwritten by the value `"ONE"`. Therefore, the final dictionary contains only the last value for the key `1`, which is `"ONE"`.

