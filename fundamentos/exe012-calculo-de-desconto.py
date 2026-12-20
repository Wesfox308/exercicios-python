item=float(input('digite o valor do produto'))
desconto=float(input('digite o valor do desconto'))
desconto_total=desconto/100
preco_atual=item-(item*desconto_total)
print(f'o preço normal seria de {item} reais , entretanto na black friday com desconto de % {desconto}  fica apenas por {preco_atual} reais')