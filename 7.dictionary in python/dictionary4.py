n = int(input("enter the number of student for which you want to create dictionary : "))
grade = ("A",'B','C','D','F','R')
result = {}
while len(result)<n:
    roll_no = int(input("enter roll number of the student : "))
    grades = input("enter grade of the student (A/B/C/D/F/R) : ")
    grades = grades.upper()
    if grades not in grade:
        print("please enter a valid grade.")
    elif roll_no not in result:
        result[roll_no]=grades
    else:
        print("this roll number already existed,please enter another roll number.")
print(result)
    