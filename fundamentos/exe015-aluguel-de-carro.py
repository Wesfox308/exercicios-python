dias=float(input('quantos dias vai ser o aluguel do carro?'))
km=float(input('quantos km andou?'))
dias_aluguel=dias*60
km_rodado=km*0.15
total_preco=dias_aluguel+km_rodado
print('voce alugou por {} dias , andou {} km, portando o total vai ser R${} reais '.format(dias,km,total_preco))