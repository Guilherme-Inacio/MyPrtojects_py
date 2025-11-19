from random import randint
v=0
while True:
    jogador = int(input('Digite um numero:'))
    computador = randint(1,10)
    total = jogador + computador
    resp = ' '
    while resp not in 'PI':
        resp=str(input('Voce escolhe par ou impar? [P/I]')).upper().strip()
    print(f'voce jogou {jogador} e o computador jogou {computador}, e deu {total}')
    print('DEU PAR' if total % 2 ==0 else 'Deu impar')
    if resp == 'P':
        if total % 2 ==0:
            print('VOCE VENCEU')
            v = v + 1
        else:
            print('VOCE PERDEU')
            break
    if resp == 'I':
        if total % 2== 1:
            print('VOCE VENCEU')
            v = v = 1
        else:
            print('VOCE PERDEU')
            break


