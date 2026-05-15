import numpy as np

#finding the datatype and changing the datatype of array

arr = np.array(['a','b','c','d','e'])
arr1 = np.array([10,20,30,40,50])
arr2 = np.array(['rahul','manish','amit','abhimanyu','don'])
arr3 = np.array(['10','30','50','70','90'])
arr4 = arr3.astype('int')
arr5 = arr1.astype(str)
arr6 = arr4.astype(float)

print(arr)
print(arr.dtype)

print("\n")
print(arr1)
print(arr1.dtype)

print("\n")
print(arr2)
print(arr2.dtype)

print("\n")
print(arr3)
print(arr3.dtype)

print("\n")
print(arr4)
print(arr4.dtype)

print("\n")
print(arr5)
print(arr5.dtype)

print("\n")
print(arr6)
print(arr6.dtype)





