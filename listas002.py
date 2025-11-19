numeros = list()
while True:
    n = int(input('Digite o valor:'))
    if n not in numeros:
        numeros.append(n)
        print('Valor adicionado com sucesso!')
    else:
        print('Valor ja adicionado antes! digite outro!')
    resp = str(input('Deseja continuar?[S/N]'))
    if resp in 'Nn':
        break
numeros.sort()
print(f'Os numeros digitados foram: {numeros}')