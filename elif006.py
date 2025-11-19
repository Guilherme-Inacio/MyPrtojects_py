from datetime import date
data =int(input('digite o ano que o atleta nasceu:'))
ano = date.today().year
idade= ano-data
if idade<=9:
    print('O atleta tem {} anos, e faz parte do time mirim.'.format(idade))
elif idade>9:
    print('O atleta tem {} anos, e faz parte do time profissional.'.format(idade))


