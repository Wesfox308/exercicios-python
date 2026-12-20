frase=str(input("Digite uma frase: "))
frase=frase.upper().replace(" ","")
frase_reversa=frase[::-1]

print(f"a palavra {frase} ao inverso é {frase_reversa}")
if frase==frase_reversa:
    print("temos um polindrono")
else:
    print("nao temos um polindromo")