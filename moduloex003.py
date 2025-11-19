import random
a1 =str(input('nome do primeiro aluno:'))
a2 =str(input('nome do segundo aluno:'))
a3 =str(input('nome do terceiro aluno:'))
a4 =str(input('nome do quarto aluno:'))
lista = [a1, a2, a3, a4]
escolha = random.choice(lista)
print('O aluno escolhido é:{}'.format(escolha))

