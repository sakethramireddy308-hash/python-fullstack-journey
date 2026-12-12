n=int(input("Enter a number:"))
s=int(input("Enter a strating number:"))
e=int(input("Enter a ending number:"))

print("Multiplication Table")

for i in range(s,e+1):
    print(f"{n} X {i} = {n*i}")
    