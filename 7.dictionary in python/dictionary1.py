#creating dictionary
dic = {"name":"johncena","age":40,"weight":100,"sallery":15000000000}
print(dic)
print(type(dic))
#creating dictionary using list.we have to pass keys and values in list using tuples.
dic1 = [("name","johncena"),("age",40),("weight",100),("sallery",15000000000)]
print(dict(dic1))
print(type(dic1))

print(len(dic1))
print(len(dic))