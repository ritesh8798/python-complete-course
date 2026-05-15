for i in range(1,5):
    for j in range(1,5):
        print(j,end=" ")
    print()
print("\n")

for i in range(1,5):
    for j in range(1,5):
        if j<=5-i:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()

print("\n")

for i in range(1,5):
    for j in range(1,5):
        if j<=i:
            print(j,end=" ")
        else:
            print(" ",end=" ")
    print()