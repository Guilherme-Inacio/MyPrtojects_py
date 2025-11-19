def maior(*num):
    maior=0
    cont=0
    print('---'*25)
    print('Os valores avaliados foram:')
    for valor in num:
        print(f'{valor}...',end= '', flush=True)
        if cont == 0:
            maior = valor
        else:
            if valor > maior:
                maior = valor
        cont = cont + 1
    print(f' A quantidade de numeros valiados foram {cont}')
    print(f'O maior numero da lista é {maior}')


maior(2,5,8,9,3,1)
maior(8,4,5)
maior(0,3)
maior(7)
maior()
