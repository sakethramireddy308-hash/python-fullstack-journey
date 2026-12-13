class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary
    def display(self):
        print("\nEmployee Details:")
        print("Name:",self.name)
        print("Employee ID:",self.employee_id)
        print("Salary:",self.salary)

class Developer(Employee):
    def __init__(self,name,employee_id,salary,programming_language):
        super().__init__(name,employee_id,salary)
        self.programming_language=programming_language

    def display(self):
        super().display()
        print("Programming Language:",self.programming_language)


d1=Developer("Saketh",101,50000,"Python")
d2=Developer("Rahul",102,60000,"Java")

d1.display()
d2.display()