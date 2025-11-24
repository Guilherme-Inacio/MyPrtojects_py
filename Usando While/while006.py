resp = 's'
soma = 0
media = 0
quant = 0
maior = 0
menor = 0
while resp in 'Ss':
    num = int(input('Digite um valor:'))
    soma = soma + num
    quant = quant + 1
    if quant == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = str(input('Quer continuar? [S/N]')).upper().strip()
media = soma/quant
print('A media dos numeros é {:.2f}.'.format(media))
print('O maior numero é {} e o maior é {}'.format(maior,menor))