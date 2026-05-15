import random
 
num = random.randint(10,99)
print(num)

print(random.randrange(5,10))

ls = [10,20,30,40,50,60,70]
random.shuffle(ls)
print(random.choice(ls))
print(ls)

print(random.uniform(1.5,8.5))
