string = input("enter yoyur string ; ")
l = len(string)
i = 0
while i < l:
    print(string[i],end=' ')
    i+=1
print()

for i in string[::-1]:
    print(i,end=" ")
print()

New = "STRING"
sliced = New[0:3] 
print(sliced * 5 , end=" ")