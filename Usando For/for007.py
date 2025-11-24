primeiro =int(input('digite o primeiro termo:'))
razao =int(input('digite a razao:'))
decimo= primeiro + (11 -1) * razao
for c in range(primeiro,decimo,razao):
    print('{}'.format(c), end=' ')
print('ACABOU')
