temp = list()
princ = list()
maior = menor = 0
while True:
    temp.append(str(input('digite o nome: ')))
    temp.append(float(input('digite o peso: ')))
    if len(princ) == 0:
        maior = menor = temp[1]
    else:
        if temp[1] > maior:
            maior = temp[1]
        if temp[1] < menor:
            menor = temp[1]
    princ.append(temp[:])
    temp.clear()
    resp = str(input('deseja continuar? [S/N]'))
    if resp in 'Nn':
        break
print('Voce registrou {} pessoas'.format(len(princ)))
print('o maior peso foi de {}KG. De '.format(maior),end=' ')
for p in princ:
    if p[1] == maior:
        print(f'{p[0]}')
print('o menor peso foi de {}KG. De '.format(menor),end=' ')
for p in princ:
    if p[1] == menor:
        print(f'{p[0]}')
