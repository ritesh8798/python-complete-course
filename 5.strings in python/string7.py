#center fucntion
string = "hello india"
string1 = string.center(len(string)+20,"*")
string2 = string.center(21,'"')
string3 = string.center(31,"-")
print(string1)
print(string2)
print(string3)

#zfill fuction
str4 = string.zfill(16)

str1 = "-285"
str2 = "300"

s1 = str1.zfill(10)
s2 = str2.zfill(10)
print(s1)
print(s2)
print(str4)