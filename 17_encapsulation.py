class student:
        
    def __init__(self,marks=85):
        self.__marks=marks

    def show_marks(self):
        print("Marks:",self.__marks)

    def update_marks(self,new_marks):
        if new_marks>=0 and new_marks<=100:
            self.__marks=new_marks
        else:
            print("Invalid marks!")

s=student()
s.show_marks()
s.update_marks(60)
s.show_marks()


   


