km =float(input('digite quantos KMs tera a sua viagem e descubra quanto vai custar:'))
if km<=200:
  resultado = km * 0.50
  print('Voce vai gastar {}R$ na sua viagem!'.format(resultado))
else:
    resultado = km * 0.45
    print('Voce vai gastar {}R$ na sua viagem!'.format(resultado))


