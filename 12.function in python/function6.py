def detail(name,employee_data):
    print(f"name of employee is {name} and age of employee is {employee_data}.")

#if arguement in the function are immutable than it will print different value for different arguement.
detail("deepak",28)
detail("rohit",26)
detail("kapil",29)

#if default arguement in the functionn is mutable like list,dictionary and tuple.
def details(name,emp_data = []):
    emp_data.append(name)
    print("updated data is",emp_data)

#if our default arguement is mutable than it will return updated data not new new data.
details("raghav")
details("keshav")
details("vipin")
details("mohit")

#if we want to fix this problem,than we have to do like this.
def details1(name,emp_data_1 = None):
    if emp_data_1 is None:
        emp_data_1 = []
        emp_data_1.append(name)
        print("updated data is ", emp_data_1)
#now every time when function will call every time our function will return a new list with updated value.
details1("kartik")
details1("raveena")
details1("raja")
details1("abhishek")