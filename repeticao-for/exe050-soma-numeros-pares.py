par=[]
for i in range(1,7):
    num=int(input("escreva numeros"))
    if num%2==0:
        par.append(num)

print(par)
print(sum(par))