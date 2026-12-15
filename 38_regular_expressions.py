import re

'''txt="Contact us at student@gmail.com or admin@yahoo.com"

rt=re.findall(r"[\w.]+@[\w.]+\.\w+",txt)

for i in rt:
    print(i)'''


'''txt="Python Full Stack Development"
result=re.sub(r"\s","-",txt)
print(result)'''

txt="Python-Full-Stack-Development"
res=re.split(r"[-]+",txt)
print(res)