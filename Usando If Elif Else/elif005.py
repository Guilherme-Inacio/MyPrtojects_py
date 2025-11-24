n1 =float(input('digite a primeira nota:'))
n2 =float(input('digite a segunda nota:'))
media = (n1+n2) /2
if media>=8:
    print('Parabens! A sua media foi de {}!'.format(media))
elif media>=6:
    print('Voce foi APROVADO! A sua media foi de {}.'.format(media))
elif media>=5:
    print('UFA! Por pouco! Voce foi APROVADO! A sua media foi de {}'.format(media))
elif media<5:
    print('Infelizmente voce foi reprovado. A sua media foi de {}'.format(media))
