numeros=[]
for i in range(1,500):
    if (i%2) and i%3==0:
        numeros.append(i)
print(sum(numeros))


