import random
vezes=0
palpite=int(input("Acabei de pensar em numero... vou te dar uma dica é entre 0 e 10.\n"
                  "Sera que voce consegue adivinhar?\n"
                  "Qual seu palpite?"))
numero=random.randint(0,10)
while numero != palpite :
    if numero > palpite:
        palpite=int(input("mais... tente de novo\n"
                          "qual seu palpite?"))
        vezes+=1
    else:
        palpite = int(input("menos... tente de novo\n"
                            "qual seu palpite?"))
        vezes += 1
vezes+=1
print(f"voce acertou meu numero escolhido era : {numero}\n"
      f"Voce acertou em {vezes}")
