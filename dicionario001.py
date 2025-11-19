dic= dict()
dic['nome']=str(input('Digite o nome do aluno(A):'))
dic['media']=float(input('Informe a media do aluno:'))
print(f'Nome: {dic['nome']}')
print(f'A media de {dic['nome']} é {dic['media']}.')
if dic['media'] < 7:
    print('O aluno está REPROVADO.')
else:
    print('O aluno esta APROVADO!')
