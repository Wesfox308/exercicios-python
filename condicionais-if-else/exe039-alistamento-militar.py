anonas=int(input("informe o ano de nascimento: "))
idade_atual=2026-anonas
print(f"quem nasceu em {anonas} tem {idade_atual} anos em 2026")
if idade_atual>=18:
    print('tenha um bom dia senhor ')
else:
    alistamento=18-idade_atual
    alistamento1=alistamento+2026
    print(f'ainda faltam {alistamento} anos pra voce se alistar ','\n'
          f'seu alistamento sera em {alistamento1}')
