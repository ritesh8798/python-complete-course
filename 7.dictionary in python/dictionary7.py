#setdefault take 2 arguement,by this method we search the key if the key is not presentin the dictionary than by default it will return none and also add a pair in the list with the value none.

faculty = {'mohan':150000,'dheeraj':170000,'rani':123000,'lalita':190000,'ramanuj':200000}
# salary = faculty.setdefault("abhinav")
# print(salary) #it will return none because the key abhinav is not present in the dictionary.
# print(faculty)
salary1 = faculty.setdefault("abhinav",156000)
print(salary1)#it will add a key name abhinav and return the value of abhinav is 156000.
print(faculty)
