class MarksError(Exception):
    pass

try:
    marks=int(input("Enter marks:"))

    if marks<0 or marks>100:
        raise MarksError("Invalid marks!")
    else:
        print("Marks Obtained:",marks)

except MarksError as m:
    print("Error:",m)

except ValueError:
    print("Error:Please enter numbers only!")

finally:
    print("Program completed")
