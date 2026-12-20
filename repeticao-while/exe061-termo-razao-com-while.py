primeiro = int(input("primeiro termo: "))
razao = int(input("razao: "))
quantidade = int(input("quantos termos: "))

termo = primeiro
cont = 0
while cont < quantidade:
    print(termo, end=" -> ")
    termo += razao
    cont += 1
print("FIM")