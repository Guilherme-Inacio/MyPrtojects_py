from random import randint
numeros = (randint(0,10),randint(0,10),randint(0,10),randint(0,10),randint(0,10))
print('os numeros sorteados foram:')
for c in numeros:
    print('{}'.format(c),end=' ')
print('\nO maior valor dos numeros sorteados foi o {}'.format(max(numeros)))
print(f'O menor valor dos numeros sorteados foi o {min(numeros)}')