num = [[],[]]
valor = 0
for c in range(0,7):
    valor = int(input(f'digite {c} valor: '))
    if valor % 2 == 0:
        num[0].append(valor)
    else:
        num[1].append(valor)
num[0].sort()
num[1].sort()
print('os valores  pares digitados foram: {}'.format(num[0]))
print('os valores impares digitados foram: {}'.format(num[1]))
