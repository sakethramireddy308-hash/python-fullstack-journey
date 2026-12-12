class Employee:
    company="Google"

    def __init__(self,name,salary):
        self.name=name
        self.salary=salary


    def display(self):
        print("\nName:",self.name)
        print("Salary:",self.salary)
        print("Company:",self.company)

    @classmethod
    def change_company(cls):
        cls.company="Microsoft"

    @staticmethod
    def message():
        print("\nWelcome to Employee Management System")

e=Employee("saketh",300000)
e.display()
e.change_company()
e.display()
Employee.message()

    