import random
import time
jogador=int(input("suas opções: "
                  "[0] pedra\n"
                  "[1] papel\n"
                  "[2] tesoura\n"
                  "qual é sua jogada?"))
if jogador !=0 and jogador !=1 and jogador !=2:
    print('jogada invalida, porfavor escolher 0 a 2')
print('Jo')
time.sleep(2)
print('Ken')
time.sleep(2)
print("PO!")

pc=random.randint(0,2)
print("-="*11)
print(f"O pc escolheu {pc}!\nO jogador escolheu {jogador}!")
print("-="*11)
if jogador==pc:
    print("Empate")
elif (jogador==0 and pc==2) or (jogador==1 and pc==0) or (jogador==2 and pc==1):
    print("Jogador venceu")
else :
    print("pc venceu")

