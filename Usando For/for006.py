cont = 0
soma = 0
for c in range(0,6):
    num = int(input('digite o {} valor:'.format(c)))
    if num % 2 == 0:
        soma = soma + num
        cont = cont + 1
print('voce informou {} numeros pares e a soma deles sao {}.'.format(cont,soma))




