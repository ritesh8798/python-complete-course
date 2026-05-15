import numpy as np

#indexing in 1d array

a = np.array([10,20,30,40,50])
print(a)
print(a[0])
print(a[1])
print(a[2])
print(a[3])
#negative ibnbndexing
print("\naccesing through negative indexing")
print(a[-1])
print(a[-2])
print(a[-3])

#indexing in 2d array

b = np.array([[10,20,30],[30,40,50],[50,60,70]])
print(b)
print(b[0][0])
print(b[0][1])
print(b[0][2])
print(b[1][1])
print(b[1][2])
print(b[2][0])
print(b[2][2])

#negative indexing
print("\naccesing through negative indexing")
print(b[0,-1])
print(b[0,-2])
print(b[1,-2])
print(b[1,-3])
print(b[2,-3])
print(b[2,-1])


#indexing in 3d array

c = np.array([[[1,2,3],[5,7,9]],[[10,30,50],[20,40,60]],[[0,1,2],[2,4,5]]])
print(c)
print(c[0][0][0])
print(c[0][0][2])
print(c[0][1][0])
print(c[0][1][2])
print(c[1][0][2])
print(c[1][1][1])
print(c[1][0][1])
print(c[2][0][1])
print(c[2][1][1])
print(c[2][1][0])