ficha = list()
while True:
    nome=str(input('digite o nome do aluno:'))
    nota1=float(input('digite a nota 1:'))
    nota2=float(input('digite a nota 2:'))
    media=(nota1 + nota2) / 2
    ficha.append([nome, [nota1, nota2], media])
    resp=str(input('deseja continuar? [S/N]'))
    if resp in 'Nn':
        break
print('---'*30)
print(f'{"NO.":<4}{"NOME":<10}{"MEDIA":>8}')
print('---'*30)
for i,a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8}')
while True:
    rps=int(input('deseja saber a nota de qual aluno? [DIGITE 999 PARA PARAR]: '))
    if rps == 999:
        print('FINALIZANDO')
        break
    if rps <= len(ficha) - 1:
        print(f'As notas de {ficha[rps][0]} sao {ficha[rps][1]}')
print('<<<VOLTE SEMPRE>>>')
