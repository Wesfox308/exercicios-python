s1=int(input("Digite o primeiro segmento: "))
s2=int(input("Digite o segundo segmento: "))
s3=int(input("Digite o terceiro segmento: "))
if s1<s2+s3 and s2<s1+s3 and s3<s2+s3:
    print('pode formar um triangulo')
    if s1==s2==s3:
        print('é um triangulo equilatero')
    elif s1!=s2!=s3 and s1!=s3:
        print('é um triangulo escaleno')
    else:
        print('triangulo isosceles')
else:
    print('nao tem como fazer triangulo')