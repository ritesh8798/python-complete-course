import numpy as np

ar =  np.array((25))
print(ar)
print("dimension = ",ar.ndim)
print("data type = ",ar.dtype)

ar3 = np.arange(0,10,2)
print(ar3)
print("dimension = ",ar3.ndim)
print("data type = ",ar3.dtype)

ar1 = np.zeros((2,2))
print(ar1)
print("dimension = ",ar1.ndim)
print("data type = ",ar1.dtype)

ar2 = np.ones((3,3))
print(ar2)
print("dimension = ",ar2.ndim)
print("data type = ",ar2.dtype)

ar4 = np.array([[[1,2,3],[3,4,5]],[[5,6,7],[7,8,9]]])
print(ar4)
print("dimension = ",ar4.ndim)
print("data type = ",ar4.dtype)