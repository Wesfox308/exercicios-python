n=float(input("quantos km a viagem?"))
if n<=200:
    preco=n*0.50
    print(f'voce vai fazer uma viagem de {n} km, ','\n'
          f'e o valor vai ser de R${preco} reais')
else:
    preco=n*0.45
    print(f'voce vai fazer uma viagem de {n} km, ','\n'
          f'e o valor vai ser de R${preco} reais')