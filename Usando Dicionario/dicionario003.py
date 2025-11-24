info = dict()
info['nome']=str(input('Informe o nome:'))
nasc=int(input('Informe o ano de nascimento:'))
info['cart']=int(input('Informe o numero da CTPS: [DIGITE 0 CASO NAO TENHA]'))
info['idade']=2025-nasc
if info['cart'] != 0:
    pcontrato=int(input('Informe o ano do primeiro contrato:'))
    info['salario']=float(input('Informe o salario:'))
    info['aposentadoria'] = (pcontrato-nasc) + 35
    print(f'Nome: {info['nome']}')
    print(f'Idade: {info['idade']}')
    print(f'Numero da CTPS:{info['cart']}')
    print(f'O salario de {info['salario']}R$')
    print(f'Idade para se aposentar: {info['aposentadoria']}')
else:
    print(f'Nome: {info['nome']}')
    print(f'Idade: {info['idade']}')
    print('O usuario nao apresenta CTPS')



