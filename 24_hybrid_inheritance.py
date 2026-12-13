class Person:
    def __init__(self,name,age,**kwargs):
        self.name=name
        self.age=age
        super().__init__(**kwargs)

class Student(Person):
    def __init__(self,roll_no,**kwargs):
        self.roll_no=roll_no
        super().__init__(**kwargs)

class Teacher(Person):
    def __init__(self,subject,**kwargs):
        self.subject=subject
        super().__init__(**kwargs)
class TeachingAssistant(Student,Teacher):
    def __init__(self,name,age,roll_no,subject):
        super().__init__(
            name=name,
            age=age,
            roll_no=roll_no,
            subject=subject
        )
    def display(self):
        print("\nTeaching Assistant Details:")
        print("Name:",self.name)
        print("Age:",self.age)
        print("Roll No:",self.roll_no)
        print("Subject:",self.subject)

t=TeachingAssistant("Saketh",20,9,"Python")
t.display()
