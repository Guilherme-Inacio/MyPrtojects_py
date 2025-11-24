listanum = []
maior = 0
menor = 0
for c in range(0,5):
    listanum.append(int(input(f'digite um valor na posiçao {c}:')))
    if c==0:
        maior = menor = listanum[c]
    else:
        if listanum[c] > maior:
            maior = listanum[c]
        if listanum[c] < menor:
            menor = listanum[c]
print('~~~~'*20)
print('voce digitou os numeros {}'.format(listanum))
print('o maior numero foi o {}, nas posiçoes: '.format(maior),end='')
for p,n in enumerate(listanum):
    if n==maior:
        print(f'{p}...')
print('o menor numero foi o {}, nas posiçoes: '.format(menor),end=' ')
for p,n in enumerate(listanum):
    if n==menor:
        print(f'{p}...')
