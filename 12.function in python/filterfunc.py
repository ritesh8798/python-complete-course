#filtering even numbers using filter function.
numbers = [12,17,23,24,26,36,38,44,47,51,53,56,60,63,67,70]
def even(num):
    if num%2==0:
        return True
    else:
        return False
    
filtered_object = filter(even,numbers)
print(filtered_object)

#we can print only one time we can use for loop or we can create a list to print the numbers.
# for n in filtered_object:
#     print(n)

print(list(filtered_object))


#filtering vowels from a string using filter function.
str1 = input("enter your string which you want to filter : ")
vowels_list =['a','e','i','o','u']

def vowels(chr):
    if chr in vowels_list:
        return True
    
filtered_list = filter(vowels,str1)
for i in filtered_list:
    print(i)

#filtering students whose number is greater than or equal to 85.

students = {'raj':78,'ragini':86,'shantanu':92,'kapil':74,'yogesh':100,'suhani':82,'sandhaya':89,'rohan':70}
def marks(std):
    return students[std]>=85
    
student_list = filter(marks,students)
print(list(student_list))