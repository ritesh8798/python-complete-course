num = int(input("enter number of rows:"))
k=1
for i in range(1,num+1):
    for j in range(1,k+1):
        print("*",end=" ")
    k = k + 2
    print()
print("\n")

n = int(input("enter number of rows:"))
for i in range(0,n):
    for j in range(0,n-i-1):
        print(end=" ")
    for j in range(0,i+1):
        print("*",end=" ")
        print()