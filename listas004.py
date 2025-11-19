lista = list()
par = list()
impar = list()
while True:
    num = int(input('digite um numero:'))
    lista.append(num)
    if num % 2 == 0:
        par.append(num)
    else:
        impar.append(num)
    resp = str(input('Deseja continuar? [S/N]'))
    if resp in 'Nn':
        break
print(f'os numeros digitados foram: {lista}')
print(f'os numeros pares sao {par}')
print(f'os numeros impares sao {impar}')
