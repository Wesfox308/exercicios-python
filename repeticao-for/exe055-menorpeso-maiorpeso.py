pesos=[]
for i in range(1,6):
    i=float(input("digite o seu peso: "))
    pesos.append(i)
pesos.sort()
print("o menor peso é : ",pesos[0])
print("o maior peso é : ",pesos[-1])
