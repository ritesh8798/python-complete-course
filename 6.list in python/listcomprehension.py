nums = [3,5,8,11,12,15,17,21,24,25,29,31,32,34,37,42,45,48,49,50]
square = []
for num in nums:
    square.append(num*num)
print(square)
#printing square using list comprehension
print([num*num for num in nums])
#if there is any condition than 
square1 =[]
for i in nums:
    if i%2==0:
        square1.append(i*i)
print(square1)
#printing square using list comprehension
print([i*i for i in nums if i%2==0])
#printing suqare of nested if else using list comprehension
print([i*i for i in nums if i%2==0 if i%3==0])