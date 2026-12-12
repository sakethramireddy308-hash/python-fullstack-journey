square= lambda a: a*a
print("Square:",square(5))

multiply= lambda a,b:a*b
print("Multiplication:",multiply(2,5))

test= lambda n: "Even" if n%2==0 else "Odd"
print(test(4))
print(test(5))

college="SVCET"

def student_1():
    name="Saketh"
    print("Name:",name)
    print("College:",college)

student_1()

age=18

def update():
    global age
    age=19
update()
print("Age:",age)






