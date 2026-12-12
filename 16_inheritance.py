class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print("\nName:",self.name)
        print("Age:",self.age)

class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course=course

    def details(self):
        super().display()
        print("Course:",self.course)

s1=Student("Saketh",20,"CSE AIML")
s2=Student("Naveen",21,"CSE")
s1.details()
s2.details()