primeiro = int(input("primeiro termo: "))
razao = int(input("razao: "))
quantidade = int(input("quantos termos: "))


termo = primeiro
count=1

while quantidade != 0:

    print(termo, end=" -> ")
    termo += razao
    count += 1
    if count<=quantidade:
        continue
    else:
        mais= int(input("\nQuantos termos voce quer mostrar a mais : "))
        if mais == 0:
            break
        quantidade+=mais


print(f"quantidade de termos = {quantidade}")