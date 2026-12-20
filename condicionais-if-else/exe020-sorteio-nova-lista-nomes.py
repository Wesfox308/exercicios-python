import random
lista=['pedro','ana','antonio','carlos']
resposta=input('vai querer sortear uma lista de nomes? (s/n): ').strip().lower()
if resposta == 's' or resposta == 'sim':
    nova_lista=random.sample(lista, k=len(lista))
    print(f'lista antiga {lista}')
    print(f'nova lista {nova_lista}')
else:
    print('operação cancelada')
