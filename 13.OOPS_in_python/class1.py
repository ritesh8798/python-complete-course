class Employee:
    
    def __init__(self,name,age,gender,salary):
        self.name = name
        self.age = age
        self.gender = gender
        self.salary = salary

    def employee_details(self):
        print("name of employee is :", self.name)
        print(f"age of employee {self.name} is :", self.age)
        print(f"salary of employee {self.name} is :", self.salary)
        print(f"gender of employee {self.name} is :", self.gender)

emp = Employee("Ravi",35,"Male",50000)
print(emp.employee_details())