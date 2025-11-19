geral = dict()
soma = 0
total=list()
geral['nome']=str(input('Informe o nome do jogador:'))
partidas=int(input(f'Informe quantas partidas {geral['nome']} fez:'))
for c in range(1,partidas+1):
    geral['gols']=int(input(f'Quantos gols {geral['nome']} fez no jogo {c}: '))
    soma = soma + geral['gols']
    total.append(geral['gols'])
geral['total'] = soma
print('---'*30)
print(f'Nome : {geral['nome']}, gols : {total}, total : {geral['total']}')
print('---'*30)
print(f'O nome do jogador é: {geral['nome']}.')
print(f'A sequencia de gols foram: {total}')
print(f'A soma dos gols é de {geral['total']}')
print('---'*30)
print(f'O jogador {geral['nome']} fez {partidas} partidas')
for i,v in enumerate(total):
    print(f'na partida {i+1}, fez {v} gols.')

