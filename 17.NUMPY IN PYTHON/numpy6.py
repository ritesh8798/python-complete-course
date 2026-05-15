import numpy as np

arr = np.array(10)
print(arr)
print("dimension of the array arr is",arr.ndim)
print(arr.shape)
print()

arr1 = np.array([1,2,3,4])
print(arr1)
print("dimension of the array arr1 is",arr1.ndim)
print(arr1.shape)
print()

arr2 = np.array([[5,6,7],[8,9,10]])
print(arr2)
print("dimension of the array arr2 is",arr2.ndim)
print(arr2.shape)
print()

arr3 = np.array([[[1,2,3],[4,5,6],[7,8,9]],[[11,22,33],[44,55,66],[77,88,99]],[[100,200,300],[400,500,600],[700,800,900]]])
print(arr3)
print("dimension of the array arr3 is",arr3.ndim)
print(arr3.shape)
print()