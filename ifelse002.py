from random import randint
from time import sleep
computador=randint(1,5)
print('---'*15)
print('vou pensar em um numero entre 1 e 5, tente acertar!')
print('---'*15)
jogador=int(input('tente advinhar o numero:'))
print('PROCESSANDO...')
sleep(2)
if jogador==computador:
    print('Parabéns! Voce acertou!')
else:
    print('Voce errou! eu pensei no numero {} e nao no numero {}!'.format(computador,jogador))






