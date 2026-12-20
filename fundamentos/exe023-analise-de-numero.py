num=int(input('digite um numero'))
print(f'analisando o numero {num}')
u=num //1%10
d=num //10%10
c=num //100%10
m=num //1000%10
print('unidade {}:'.format(u),'\n'
      'dezenas:',d,'\n'
      'centenas:',c,'\n'
      'milhas:',m,'\n')