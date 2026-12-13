class Student:
    def __init__(self,name,roll_no,course):
        self.name=name
        self.roll_no=roll_no
        self.course=course
    def display(self):
        print("\nStudent Details:")
        print("Name:",self.name)
        print("Roll No:",self.roll_no)
        print("Course:",self.course)

class Department:
    def __init__(self,department_name,student):
        self.department_name=department_name
        self.student=student
    def display(self):
        print("Department Name:",self.department_name)
        self.student.display()

s1=Student("Saketh",101,"CSE AIML")

d=Department("Artificial Intelligence",s1)
d.display()

