vc=float(input("Qual o valor do casa ? "))
salario=float(input("Qual o seu salario ? "))
tempo=float(input("quandtos anos voce vai pagar ? "))
mensal=(30/100)*salario
cmensal=(vc/(tempo*12))
print(f'para uma casa de {vc} reais em {tempo} anos , seria uma pretação de {cmensal:.2f} reais por mes  ')
if cmensal<mensal:
    print('emprestimo aprovado')
else:
    print('emprestimo reprovado')