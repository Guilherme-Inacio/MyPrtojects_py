sexo = str(input('informe o seu sexo [M/F]:')).strip().upper()
while sexo not in 'MmFf':
    sexo = str(input('ERRO. Digite novamente:')).strip().upper()
print('Registrado com sucesso')
