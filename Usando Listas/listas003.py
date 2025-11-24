lista = list()
while True:
    num = int(input('digite um valor: '))
    lista.append(num)
    resp = str(input('deseja continuar? [S/N]'))
    if resp in 'Nn':
        break
cont = len(lista)
print('A quantidade de numeros digitados foram {}'.format(cont))
lista.sort(reverse=True)
print('A lista de forma decrescente: {}'.format(lista))
if 5 in lista:
    print(f'O valor 5 foi SIM digitado e esta na posiçao {lista.index(5)+1}')
else:
    print('O valor 5 NAO foi digitado')
