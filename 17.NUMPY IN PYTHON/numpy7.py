import numpy as np

#reshaping 1d to 2d

a = np.array([1,2,3,4,5,6])
print("original one dimensional array is \n",a)
A = a.reshape(2,3)
print("reshaped array is \n",A)

#reshaping 3d to 1d

b = np.array([[[1,2,3],[4,5,6]],[[11,22,33],[44,55,66]]])
print("original three dimensional array is \n",b)
B = b.reshape(-1)
print("reshaped array is \n",B)