import re

text="My age is 19 and my roll number is 25"

result=re.findall(r"\d+",text)

'''if result:
    print(result)
else:
    print("Not Found")

    --->['19', '25']
'''
for i in result:
    print(i)

txt="Contact us at student@gmail.com or admin@yahoo.com"

rt=re.findall(r"[\w.]+@[\w.]+\.\w+",txt)

for i in rt:
    print(i)