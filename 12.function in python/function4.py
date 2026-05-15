def details(name,age,state='delhi'):
    return name,age,state
#after return it will not execute nothing,it will return value to where the function is called.
    print("hello world")


#when we direct print return value it will return values in a tuple.
print(details("ajay",25,"up"))
#if we want to seperate these value than we have to do unpacking of the returned tuple.

name , age , state = details("ajay",25,"up")
print(name)
print(age)
print(state)
print(details(state="haryana",age=30,name="sunil"))
print(details("krishna",36,state="bihar",))
print(details(name="akash",age=28))

