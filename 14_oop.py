class Employee:
    def __init__ (self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Salary:",self.salary)

ob1=Employee("Saketh",20,150000)
ob2=Employee("Naveen",23,200000)
ob1.display()
ob2.display()
