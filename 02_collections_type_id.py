print("----List----")

games=["khokho","volleyball","throwball"]
print("Games:",games)

games.append("shortput")
print("After Adding:",games)

games.remove("khokho")
print("After removing:",games)

print(games[0])
print("Type:",type(games))
print("Id:",id(games))

print("\n----Tuple----")

colors=("red","blue","green","red")
print("Colors:",colors)

print("First color:",colors[0])
print("Type:",type(colors))
print("ID:",id(colors))

print("\n----Set----")

num={5,10,12,14,17,10,5}

print("Numbers:",num)

num.add(50)
print("After Adding:",num)

num.remove(5)
print("After Removing:",num)
print("Type:",type(num))
print("ID:",id(num))