#join function(it converts a list,set,dictionary,tuple into string. list ------> string , set -----> string , dictionary -----> string)
l = ['p','y','t','h','o','n','3','.','0']
str1 = ''.join(l)
print(str1)
print()

dict = {"name" : "ritesh sharma" , "age" : 25 , "DOB" : 12-5-2000 , "blood group" : "AB+"}
str2 = '    '.join(dict)
print(str2)
print()

set = {"C","C++","JAVA","PYTHON","HTML5","JAVASCRIPT"}
str3 = '---->'.join(set)
print(str3)
print()

tup = ("Ram","1,2,3","ravi","deepak")
str4 = '>>>'.join(tup)
print(str4)
