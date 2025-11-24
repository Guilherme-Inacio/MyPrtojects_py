vc =float(input('informe a velocidade que o carro estava:'))
if vc>80:
    print('MULTADO! Voce exedeu o limite de velocidade que é 80KM/h')
    multa = (vc-80) * 7
    print('voce foi multado, o valor a ser pago é de {:.1f}R$'.format(multa))
print('Tenha um bom dia! Dirija com segurança!')