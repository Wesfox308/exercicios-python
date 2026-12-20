sexo=str(input("Digite seu sexo: [M/F] "))
sexo=sexo.upper()
while sexo != "M" and sexo != "F":
    sexo=str(input("Dados  invalido, escreva novamente, [M/F] "))
    sexo=sexo.upper()
print("dado correto, guardado")
