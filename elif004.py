from datetime import date
ano = int(input('informe o ano de nascimento:'))
atual = date.today().year
idade = atual - ano
dif = 18 - idade
if idade<18:
    print('voce tem {}. Faltam {} anos para o seu alistamento.'.format(idade,dif))
elif idade==18:
    print('voce tem {}. voce esta em idade de alistamento.'.format(idade))
elif idade>18:
    dif = idade - 18
    print('voce tem {}. Ja se passou {} anos da sua idade de alistamento.'.format(idade,dif))




