peso =float(input('digite o seu peso:'))
altura =float(input('digite sua altura:'))
imc= peso/altura**2
if imc<18.5:
    print('seu IMC é {:.2f}, portanto, voce esta ABAIXO DO PESO'.format(imc))
elif 18.5<=imc<=25:
    print('seu IMC é {:.2f}, portanto, voce esta com um PESO NORMAL'.format(imc))
elif 25<imc<=30:
    print('seu IMC é {:.2f}, portanto, voce esta ACIMA DO PESO'.format(imc))
elif 30<imc<=40:
    print('seu IMC é {:.2f}, portanto, voce esta OBESO'.format(imc))
elif imc>40:
    print('seu IMC é {:.2f}, portanto, voce esta com OBESIDADE MORBIDA'.format(imc))


