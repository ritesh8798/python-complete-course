value = (1,1,True)
val = (1,0,0,0,False)
value1 =(0,False,False,0)
print(all(value))#if all values are true it means no zero value or false value then it will return true.
print(all(val))
print(all(value1))
print(any(val))#if any of these true than it will return true.
print(any(value))
print(any(value1))