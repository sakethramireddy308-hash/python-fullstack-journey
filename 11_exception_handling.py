try :
    x=int(input("Enter x value:"))
    y=int(input("Enter y value:"))

    print("result:",x/y)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Please Enter Numbers Only!")

