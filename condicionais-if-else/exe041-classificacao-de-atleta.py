anos_nascimento = int(input("Digite o ano de nascimento : "))
idade=2026-anos_nascimento
print(f"o atleta tem : {idade} anos")
if idade <= 9:
    print('merim atleta')
elif idade <= 14:
    print('infantil atleta')
elif idade <= 19:
    print('junior atleta')
elif idade <= 25:
    print('senior atleta')
else:
    print('master atleta')