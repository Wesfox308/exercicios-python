salario_atual=float(input('digite seu salario atual'))
aumento=int(input('digite qual vai ser a porcentagem de aumento'))
aumento_total=aumento/100
salario_total=salario_atual+(salario_atual*aumento_total)
print(f'seu salario no final vai ser de {salario_total}reais ')