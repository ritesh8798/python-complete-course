'''
a = 154
b = 154
c = a
print(a is b)
print(c is a)
print(id(a))
print(id(b))
print(id(c))
'''
a = 10
b = 20
c = 30
d = 20
print(a is b)
print(b is c)
print(a is c)
print(b is d)
print(d is a)
print(d is c)
print(b is not c)
print(b is not d)
print(b is not a)
print(a is not c)
print(d is not a)
print(id(a))
print(id(b))
print(id(c))
print(id(d))