nome=str(input('Digite seu nome completo: '))
nome.strip(),nome.title()
print('analisando seu nome...')
print('seu nome em maiusculo é : {}'.format(nome.upper()),
      '\n''seu nome em minusculo é : {}'.format(nome.lower()),
      '\n''seu nome tem {}'.format(len(nome)),
      '\n''seu primeiro nome é {} e ele tem {} letras'.format(nome.split()[0],len(nome.split()[0])),)