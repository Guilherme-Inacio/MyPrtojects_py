cont = 0
print('~~~~~~'*20)
print('TENTE ADVINHAR UM NUMERO INTEIRO DE 0 Á 5!')
num = int(input('digite um numero inteiro de 0 á 5:'))
for comp in range(0,5):
    while num != comp:
        num = int(input('ERROU! EU PENSEI NO NUMERO {}. TENTE NOVAMENTE:'.format(comp)))
        cont = cont + 1
if cont == 0:
    print('PARABENS! VOCE ACERTOU DE PRIMEIRA!')
else:
    print('ACERTOU!!! VOCE TENTOU {} VEZES.'.format(cont))