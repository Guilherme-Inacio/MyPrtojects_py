import random
print('-*-' *20)
print('Vamos brincar de Pedra, papel e tesoura?')
jogador=int(input('''escolha; pedra, papel ou tesoura
[ 1 ] PEDRA
[ 2 ] PAPEL
[ 3 ] TESOURA
DIGITE:'''))
lista = [1,2,3,]
computador =random.choice(lista)
print('computador escolheu {}'.format(computador))
if jogador ==1 and computador ==1:
    print('EMPATE')
elif jogador ==1 and computador ==2:
    print('COMPUTADOR GANHOU')
elif jogador ==1 and computador ==3:
    print('JOGADOR VENCEU')
if jogador ==2 and computador ==1:
    print('JOGADOR VENCEU')
elif jogador ==2 and computador ==2:
    print('EMPATE')
elif jogador ==2 and computador ==3:
    print('COMPUTADOR VENCEU')
if jogador ==3 and computador ==1:
    print('COMPUTADOR VENCEU')
elif jogador ==3 and computador ==2:
    print('JOGADOR VENCEU')
elif jogador ==3 and computador ==3:
    print('EMPATE')
