def activity_logger(func):
    def activity(*args,**kwargs):
        print("Program Started")
        result=func(*args,**kwargs)
        print("Program Ended")
        return result
    return activity


@activity_logger
def calculated_marks(name,marks):
    print("Calculating Marks...")
    if marks>=40:
        return "You are Passed"
    else:
        return "You are Failed"
    
result=calculated_marks("Saketh",75)
print(result)