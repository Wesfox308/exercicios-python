soma=0
mais_velho=0
nome_velho=""
f_nova=0
for i in range(1,5):
    print( 10*"-=", i ,"=-"*10)
    nome=str(input("digite o nome seu nome: "))
    idade=int(input("digite sua idade: "))
    sexo=str(input("digite seu sexo [M/F]: "))
    sexo=sexo.upper()

    soma+=idade
    if sexo=="M":
        if idade>mais_velho:
            nome_velho=nome
            mais_velho=idade

    else:
        if idade<20:
            f_nova+=1
media_idades=soma/4
print(f"a media da idade das pessoas desse grupo é {media_idades} anos")
print(f'o homem maisvelho se chama {nome_velho} com {mais_velho} anos')
print(f'o numero de mulheres com menos de 20 anos é {f_nova}')
