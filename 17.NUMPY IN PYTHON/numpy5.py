import numpy as np

#slicing in 1D array

arr = np.array([10,20,30,40,50])
print(arr[0:5])
print(arr[0:3])

#slicing in 2D array

arr1 = np.array([[0,1,2,3,4,5],[6,7,8,9,10,11],[12,13,14,15,16,17]])
print(arr1[0,:5])
print(arr1[0,:5:2])
print(arr1[0,::-1])
print(arr1[1,::-1])
print(arr1[1,::2])
print(arr1[1,::-2])
print(arr1[1,1:4:])
print(arr1[2,1:4:])
print(arr1[2,::])
print(arr1[2,::-1])
print(arr1[0:4,2:6])