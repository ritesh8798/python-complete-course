def outer():
    print("this is outer function.")
    def inner():
        print("this is inner function and it always called inside the outer function,we can't call outside the outer function.")
        print("thank you !!")
    inner()
outer()
#if we try to call the inner function ouutside the outer function than it will raise name error.
#inner()

#local variable and global variable 

x = 10

def func1():
    x = 15
    print("number of local variables in func2() is = ",len(locals()))
    print("the local variables of func1() are here :",locals())#here we get dictionary of 1 item.
    print(f"this is local variable for func1(), for this value of x is {x}.")
#if there are local variables inside the function and if we print it then we get a dictionarty of variables and their value.
#if there is no variables inside the function then it will return an empty dictioanry.
def func2():
    print("number of local variables in func2() is = ",len(locals()))
    print("the local variables of func2() are here :",locals()) #here we get empty dictionary
    print(f"the value of x for this func2() is {x} and this x is called global variable.")
    print("-"*60)
    func1()

func2()

