#1. Variable length positional arguement
def addition(a,b):
    return a+b

print(addition(10,20))
print(addition(500,200))

print("-"*50)
#if we pass three arguement in the addition function than it will raise error.
#print(addition(1000,1200,500))

#to solve this problem there is concept of variable length positional arguement 

def add(*nums):
    print(nums) #it will return tuple of the numbers .
    sum = 0
    for i in nums:
        sum = sum + i
    return sum

print(add(10,20,30))
print(add(10,20))
print(add(10,20,30,40))

print("-"*50)

#2. variable length keyword arguement 
def multi(**nums):
    print(nums)
    val = list(nums.values())
    print(val)
    mul = 1
    for i in val:
        mul = mul*i
    return mul

print("the multiplication of the given numbers is = ",multi(n1=10,n2=20,n3=30,n4=40))    
print("the multiplication of the given numbers is = ",multi(n1=10,n2=20))   
print("the multiplication of the given numbers is = ",multi(n1=5,n2=2,n3=3))    