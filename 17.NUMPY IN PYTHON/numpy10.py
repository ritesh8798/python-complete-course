import numpy as np

a = np.array([1,2,3,4])
b = np.array([11,12,13,14])
for i in a:
    print(i)
print()

for j in b:
    print(j)
print()

res = np.stack((a,b))
print(res)

res1 = np.hstack((a,b))
print(res1)

res2 = np.vstack((a,b))
print(res2)

res3 = np.dstack((a,b))
print(res3)

res4 = np.column_stack((a,b))
print(res4)
