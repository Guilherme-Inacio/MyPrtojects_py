from random import randint
v = 0
p = 0
while True:
    jogador = int(input('Digite um numero de 0 a 10: '))
    computador = randint(1,10)
    total = jogador + computador
    resp = ' '
    while resp not in 'PIS':
        resp=str(input('Voce escolhe par ou impar? [P/I] (s para sair): ')).upper().strip()
    print(f'voce jogou {jogador} e o computador jogou {computador}, e deu {total}')
    print('DEU PAR!' if total % 2 == 0 else 'Deu impar!')
    if resp == 'P':
        if total % 2 == 0:
            print('VOCE VENCEU!')
            v = v + 1
        else:
            print('VOCE PERDEU!')
            p = p + 1
    if resp == 'I':
        if total % 2 == 1:
            print('VOCE VENCEU!')
            v = v + 1
        else:
            print('VOCE PERDEU!')
            p = p + 1

    elif resp == 'S':
        print('JOGO FINALIZADO')
        print(f'VOCE TEVE {v} VITORIAS!')
        print(f'VOCE TEVE {p} DERROTAS!')
        break