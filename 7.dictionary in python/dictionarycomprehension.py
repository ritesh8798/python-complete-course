nums =[1,2,3,4,5,6]
dic ={}
for i in nums:
    dic[i]=i*i
print(dic)

#dictionary comprehension
print({ i:i*i for i in nums})