num = (int(input('digite um numero:')),int(input('digite um numero:')),
       int(input('digite um numero:')),(int(input('digite um numero:'))))
print('voce digitou os numeros {}'.format(num))
print('o numero 9 parece {} vez(es)'.format(num.count(9)))
print('o numero 3 esta na posiçao {}'.format(num.index(3)+1))
print('os numeros pares sao:',end=' ')
for c in num:
    if c % 2 ==0:
        print(c,end=' ')
