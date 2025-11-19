soma = 0
cont = 0
num = int(input('Digite um numero [DIGITE 999 PARA PARAR]:'))
while num != 999:
    soma = soma + num
    cont = cont + 1
    num=int(input('Digite outro numero [DIGITE 999 PARA PARAR]'))
    if num == 999:
        print('PROGRAMA ENCERRADO')
print('Foram {} numeros digitados e a soma de todos eles é {}.'.format(cont,soma))

