nome=str(input('digite frase  ')).lower().strip()
print(f'a palavra A apareceu {nome.count('a')} vezes','\n'
      f'a primeira letra A apareceu no indice {nome.find('a')+1}','\n'
      f'a ultima letra A apareceu o indice {nome.rfind('a')+1}','\n')