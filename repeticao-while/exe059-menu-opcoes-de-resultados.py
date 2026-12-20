escolha=0
n1 = int(input("escreva um valor: "))
n2 = int(input("escreva outro: "))
while escolha != 5:

    print("-="*10)
    escolha = int(input("Entre as opções:\n "
                        "[1] Somar\n "
                        "[2] Multiplicar\n "
                        "[3] Maior\n "
                        "[4] Novos numeros\n "
                        "[5] Sair\n "
                        ">>>>Qual voce escolhe?\n"))
    while escolha not in [1,2,3,4,5]:
        print("!="*10)
        escolha=int(input("valor invalido, por favor tente novamente:\n "
                        "[1] Somar\n "
                        "[2] Multiplicar\n "
                        "[3] Maior\n "
                        "[4] Novos numeros\n "
                        "[5] Sair\n "
                        ">>>>Qual voce escolhe?\n"))


    if escolha==1:
        soma=n1+n2
        print(f' * A soma dos numeros dá : {soma}')

    elif escolha==2:
        multiplicar=n1*n2
        print(f'*A multiplicação dos numeros dá : {multiplicar}')

    elif escolha==3:
        if n2>n1:
            print(f'*Entre os numeros dados , o numero {n2} é maior que o numero {n1}')

        elif n2==n1:
            print('valores são iguais')

        else:
            print(f'*Entre os numeros dados , o numero {n1} é maior que o numero {n2}')

    elif escolha==4:
        n1=int(input("escreva um novo numero: "))
        n2=int(input("escreva outro novo numero: "))

print("fim")
