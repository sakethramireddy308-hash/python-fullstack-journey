class StudentActivity:
    def __enter__(self):
        print("Student Activity Started")
        return self
    def __exit__(self,exc_type,exc_value,traceback):
        print("Student Activity Completed")

with StudentActivity() as obj:
    print("Learning Python Fullstack")