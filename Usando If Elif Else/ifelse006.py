ano =int(input('digite o ano que voce quer analisar:'))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('o ano de {} é BISSEXTO!'.format(ano))
else:
    print('o ano de {} nao é bissexto'.format(ano))



