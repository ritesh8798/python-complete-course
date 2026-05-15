#1. function without arguement and without return value
def display():
    print("welcome learners this is python function.")

display()
#if we want to check what we got in return,this a function without return value that's why it will return none. 
print(display())

#2. function with arguemnet and wihtout return value
def profile(message):
    print(f"my name is {message}")

#it also return none because this is a function of arguement and without return value.
print(profile("ritesh"))
#if we only call the function than it will not return none if we print our function than it return none.
profile("manish kumar")
    
#3. function without arguement and with return type
def function_1():
    print("hello world my name is python.")
    name = input("enter your name which you want to return :")
    return name

#if we only call function_1 but we not print the value than it will execute only print statement,it will not return name value.
function_1()
#now we print the function_1 than it will return the value if we not print than it will return nothing
print(function_1())