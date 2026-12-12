def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

x=int(input("Enter x value:"))
y=int(input("Enter y value:"))

print("\n---Calculator---")

print("Addition:",add(x,y))
print("Subtraction:",subtract(x,y))
print("Multiplication:",multiply(x,y))

if y!=0:
    print("Division:",divide(x,y))
else:
    print("Division is not possible by zero")