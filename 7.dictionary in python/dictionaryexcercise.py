#program that prints the capital of a country given the name of the country
a ={}
c = 'y'
while c == 'y':
    i = input('enter country:')
    j = input('enter capital of the given country:')
    a[i]=j
    c = input("add more ...(y/n):")
print(a)
t = input("country name:")
if t in a :
    print("capital name",a[t])
else:
    print("sorry no data exist")