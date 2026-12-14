def my_dec(func):

    def dec():
        print("Program Started")
        func()
        print("Program Ended")

    return dec

'''@my_dec
def student():
    print("Student Details")

student()'''

def student():
    print("Student Details")

obj=my_dec(student)
obj()
