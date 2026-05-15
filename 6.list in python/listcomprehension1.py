numbers = [1,2,3,5,7,8,9,11,12,13,17,22,24,25,27,28,29,31,33,36,38,41,44,47,50]
result =[]
for num in numbers:
    if num%2==0:
        result.append(num*num)
    else:
        result.append(num*num*num)
print(result)

#printing using list comprehension
print([num*num if num%2==0 else num*num*num for num in numbers])

#nested loops 
lst =[]
for i in range(1,5):
    for j in range(5,10):
        lst.append(i*j)
print(lst)
#now using list comprehension
print([i*j for i in range(1,5) for j in range(5,10)])