maior=[]
menor=[]
adulto=0
for i in range(1,8):
    i=int(input("em que ano voce nasceu: "))
    adulto=2026-i
    if adulto>=18:
        maior.append(adulto)
    else:
        menor.append(adulto)
print("das pessoas entrevistadas , somente sao adultas :" ,len(maior))
print("das pessoas entrevistadas , somente sao crianças :" ,len(menor))