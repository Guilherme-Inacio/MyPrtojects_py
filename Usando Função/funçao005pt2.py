def voto():
    ano = int(input('Digite o ano de nascimento:'))
    idade = 2025 - ano
    if 18 <= idade <= 65:
        print(f'Com {idade} anos: o voto é OBRIGATORIO!')
    elif idade<16:
        print(f'Com {idade} anos: o voto NAO É obrigatorio!')
    elif idade>65 or 16<= idade < 18:
        print(f'Com {idade} anos: o voto é OPCIONAL')


print('---'*30)
voto()
