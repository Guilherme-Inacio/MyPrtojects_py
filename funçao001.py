def lin():
    print('---'*30)


def area(larg,comp):
    a = larg * comp
    print(f'O comprimento do terreno de {larg}X{comp} é de {a}m2')


lin()
print('CONTROLE DE TERRENO')
lin()
n1 = float(input('informe a largura (m) do terreno:'))
n2 = float(input('informe o comprimento (m) do terreno:'))
area(n1,n2)
