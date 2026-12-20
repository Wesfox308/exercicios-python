peso=float(input("digite seu peso"))
altura=float(input("digite sua altura"))
imc=peso/(altura*altura)
print(f'seu imc {imc}')
if imc<18.5:
    print('de acordo com o imc, voce eata abaixo do peso ideal')
elif imc>=18.5 and imc<25:
    print('de acordo com o imc, voce esta no seu  peso ideal')
elif imc>=25 and imc<30:
    print('de acordo com o imc, voce esta com sobrepeso')
elif imc>=30 and imc<40:
    print('de acordo com o imc, voce eata obeso')
else:
    print('de acordo com o imc, voce esta com obesidade morbita')