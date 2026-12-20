preco=float(input("digite o preco da compra"))
forma=int(input("digite sua forma de pagamento\n"
                "[1] á vista dinheiro\n"
                "[2] á vista cartão\n"
                "[3] 2x no cartão\n"
                "[4] 3x no cartao\n"
                "qual a opção?"))
if forma !=1 and forma !=2 and forma !=3 and forma !=4:
    print('resposta desconhecida, porfavor digite um numero entre 1 a 4')
elif forma==1:
    des=preco-((10/100)*preco)
    print(f'por pagar a vista em dinheiro/cheque, voce recebe um desconto de 10%,'
          f' portanto o total a ser pago será de {des}')
elif forma==2:
    des =preco- ((5 / 100) * preco)
    print(f'por pagar a vista no cartão, voce recebe um desconto de 5%,'
          f' portanto o total a ser pago será de {des}')
elif forma==3:
    print(f'por pagar 2x no cartão o preço é normal {preco} ')
else:
    des = ((20/ 100) * preco) + preco
    print(f'por pagar 3x no cartão, voce recebe um valor de juros  de 20%,'
          f' portanto o total a ser pago será de {des}')