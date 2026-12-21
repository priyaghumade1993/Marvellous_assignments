lst = [10,20,30]
tpl = (10,20,30)

lst[0] = 100
tpl[0] = 100  #TypeError, as tuple is immutable it does not support item assignment.