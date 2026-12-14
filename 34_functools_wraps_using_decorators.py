from functools import wraps

def activity_logger(func):

    @wraps(func)
    def wrapper(*args,**kwargs):
        print("Student Activity Started")
        return func(*args,**kwargs)
    return wrapper

def activity_status(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        result=func(*args,**kwargs)
        print("Student Activity Completed")
        return result
    return wrapper

@activity_logger
@activity_status
def student(name,marks):
    "checks student marks and returns pass or fail"
    if marks>=40:
        return "Pass"
    else:
        return "Fail"

result=student("Saketh",85)
print("Result:",result)
print(student.__name__)
print(student.__doc__)
    
