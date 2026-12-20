import random
nome=["pedro","carlos","antonio","luiz"]
resposta=input('voce quer sortear um nome? (s/n): ').strip().lower()
if resposta == 's' or resposta == 'sim':
    sorteado=random.choice(nome)
    print(f'sorteado: {sorteado}')
else:
    print('operação cancelada')