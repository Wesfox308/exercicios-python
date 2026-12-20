n1 = int(input("Digite a primeira nota : "))
n2 = int(input("Digite a segunda nota : "))
n3 = int(input("Digite a terceira nota : "))
n4 = int(input("Digite a quarta nota : "))
resultado = (n1 + n2 + n3 + n4) / 4
print(f'o aluno recebeu media {resultado}')
if resultado > 6:
    print('aprovado')
elif resultado==6 :
    print('quase nao passa, mas foi aprovado')
else:
    print('reprovado ')