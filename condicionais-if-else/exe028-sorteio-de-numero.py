import random
lista = [1,2,3,4,5]
numero=random.choice(lista)
leia = int(input('digite um numero de 1 a 5 '))
if leia==numero:
    print('voce acertou meu numero')
else:
    print('voce errou')
    print(numero, ' é meu numero')

