class Person:
    def __init__(self,name,age,**kwargs):
        self.name=name
        self.age=age
        super().__init__(**kwargs)

class Employee:
    def __init__(self,employee_id,salary,**kwargs):
        self.employee_id=employee_id
        self.salary=salary
        super().__init__(**kwargs)

class Manager(Person,Employee):

    def __init__(self,name,age,employee_id,salary):

        super().__init__(
            name=name,
            age=age,
            employee_id=employee_id,
            salary=salary
        )
       
    def display(self):
        print("\nDetails:")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Employee_ID:",self.employee_id)
        print("Salary:",self.salary)

m=Manager("Saketh",18,1234,50000)
m.display()