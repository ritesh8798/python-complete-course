#adding items in to the dictionary using loop
n = int(input("for how many students do you want to create dictionary :"))
students = {}
for i in range(n):
    name = input("enter the name of student : ")
    city = input("enter the city of the student : ")
    students[name]=city
print(students)