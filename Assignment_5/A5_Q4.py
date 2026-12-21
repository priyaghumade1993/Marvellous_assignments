#Que 4)-->predict the output.

ba = bytearray([65,66,67])
ba[0] = 97
print(ba)

#why is this allowed?
#the output of the code will be: bytearray(b'aBC')
#bytearray is mutable, so its elements can be changed after creation.


