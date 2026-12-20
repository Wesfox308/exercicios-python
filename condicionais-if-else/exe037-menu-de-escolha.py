num=int(input('digite um numero inteiro: '))
escolha=int(input('=======Escolha uma das bases de coversão:=====''\n'
              '[ 1 ] converter pra Binario''\n'
              '[ 2 ] converter pra Octal''\n'
              '[ 3 ] converter pra Hexadecimal''\n'
              'resposta:'))

if escolha==1:
    print('voce escolheu a opção 1:','\n'
          f'convertendo....')
    print(bin(num)[2:])
elif escolha==2:
    print('voce escolheu a opção 2:', '\n'
          f'convertendo....')
    print(oct(num)[2:])
else:
    print('voce escolheu a opção 3:', '\n'
          f'convertendo....')
    print(hex(num)[2:])