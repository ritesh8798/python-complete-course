# #function as an arguement 
# def display():
#     f_name = input("enter your first name : ")
#     l_name = input("enter your last name : ")

#     return f_name +" "+ l_name

# def printer(func):
#     print(func())
        
# printer(display)

# #returning function

# def func():
#     print("hello learners !!!!")
#     def func1():
#         print("how are you all ?")
#     return func1

# #func return func1 we assign this into a variable new and when we call this new the func1() will called and next statement will be printed 
# print("this function will return func1()",func())
# print("now we assign this func() into a new variable .")
# var = func()
# print("now we call this var() because this will work as func1().")
# var()

#higher order function

def add(n1,n2):
    return n1 + n2

def new(func):
    print(func(10,20))

new(add) #new function is called higher order function because we are calling a function in this new function.