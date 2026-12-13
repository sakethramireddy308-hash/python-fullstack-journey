class Student:

    def __init__(self,name,roll_no,marks):
        self.name=name
        self.roll_no=roll_no
        self.__marks=marks

    def display(self):
        print("\nStudent Details:")
        print("Name:",self.name)
        print("Roll No:",self.roll_no)
        print("Marks:",self.__marks)

    def update_marks(self,marks):

        print("\nUpdating ",self.name,"'s marks...")

        if 0<=marks<=100:
            self.__marks=marks
            print("Marks updated successfully!\n")
        else:
            print("Invalid Marks! Marks Unchanged!")

s1=Student("Saketh",101,85)
s2=Student("Rahul",102,90)

s1.display()
s2.display()

s1.update_marks(95)
s1.display()