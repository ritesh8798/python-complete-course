import numpy as np

#iterating on a 1d array

a = np.array([1,2,3,4,5])
print("original array is \n",a)
print()

for i in a:
    print(i)

print("type of data = ",type(a))
print("dimension of the array is =",a.ndim)
print("data type = ",a.dtype)

#iterating on a 2d array

b = np.array([[1,2,3],[4,5,6],[7,8,9]])

for i in b :
    print(i)
print("type of data = ",type(b))
print("dimension of the array is =",b.ndim)
print("data type = ",b.dtype)

c = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])

for i in c:
    print(i)

print("type of data = ",type(c))
print("dimension of the array is =",c.ndim)
print("data type = ",c.dtype)