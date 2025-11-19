num = int(input('Digite o numero e descubra a sua tabuada:'))
while num >=0:
    for c in range(1,11):
        print('{} X {} = {}'.format(num,c,num*c))
    num = int(input('Digite um numero (numero negativo para encerrar):'))
    if num<0:
        break
print('PROGRAMA ENCERRADO')
print('FIM')