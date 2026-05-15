s = {10,20,30,10,20,30,5040,50,60,10,20,30}
print(s)
print(type(s))

#empty set
s1 = set()
print(s1)
print(type(s1))

#set is mutable data type but we can keep only immutable data in set like string,tuple,integer,float etc. 
s2 = {"monday","tuesday",14.26,15,16.56,17,("a","b","c")}
print(s2)
print(type(s2))

#creating a set of range.
s3 = set(range(5))
print(s3)

#if we add list in set it will raise a error
# s3 = {10,3.5,["python3.0",2025]}
# print(s3)
# print(type(s3))