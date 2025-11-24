from random import randint
def sorteia(lista):
    print('sorteando os seguintes numeros: ')
    for cont in range(0,5):
        n = randint(1,10)
        lista.append(n)
        print(f'{n}...',end='',flush=True)
    print('ACABOU!')


def somapar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma = soma + valor
    print(f'somando os valores pares {lista} a soma é {soma}.')


numeros = list()
sorteia(numeros)
somapar(numeros)




