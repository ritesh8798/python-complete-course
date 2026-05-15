#reversing a string using for loop
name = input("enter your string : ")
print("the original string is :", name)
reverse_name = ''
for char in name:
    reverse_name = char + reverse_name

print("the reversed string using for loop is :", reverse_name)
print()

#reversing a string using while loop

rev_name = ''
count = len(name)
while count>0:
    rev_name = rev_name + name[count - 1]
    count-=1
print("the reversed string using while loop is:", rev_name)    