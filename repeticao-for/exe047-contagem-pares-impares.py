impar=[]
par=[]
for i in range(1,6):
    i=int(input("escreva um numero inteiro"))
    if i%2==0:
       par.append(i)
    else:
        impar.append(i)
print(f" os pares são {par}")
print(f" os impares sao {impar}")