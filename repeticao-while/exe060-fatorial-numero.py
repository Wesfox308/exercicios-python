numero=int(input("digite um numero"))
fatorial=1
i=numero
while i>0:
    fatorial *= i
    print(i, end=" x " if i > 1 else " = ")
    i -= 1
print(fatorial)