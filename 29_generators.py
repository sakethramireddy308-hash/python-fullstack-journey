def numbers():
    for i in range(1,6):
        yield i

x= numbers()

for k in x:
    print(k)

odd_numbers=(n*5 for n in range(1,6) if n%2!=0)

for i in odd_numbers:
    print(i)