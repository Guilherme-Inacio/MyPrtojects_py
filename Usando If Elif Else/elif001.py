nome = str(input('digite seu nome:')).upper()
if nome == 'GUILHERME':
    print('Que nome bonito voce tem!')
elif nome == 'JOAO' or nome == 'DAVI' or nome == 'GABRIEL':
    print('Voce tem um nome familiar')
elif nome == 'MARIA' or nome == 'BIA' or nome == 'GABI':
    print('voce tem um belo nome feminino!')
else:
    print('voce tem um nome bem comum.')
print('Prazer em conhecer, {}'.format(nome))

