cont = 0
soma = 0
num = int(input('digite um numero: [DIGITE 999 PARA ENCERRAR]:'))
while num != 999:
    soma = soma + num
    cont = cont + 1
    if num == 999:
        break
    num = int(input('digite um numero: [DIGITE 999 PARA ENCERRAR]:'))
print(f'foram {cont} numeros digitados e a soma deles é {soma}.')
