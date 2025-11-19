salario =int(input('informe o seu salario:'))
if salario >1250:
  n1 = (salario/100) * 10
  n2 = n1 + salario
  print('Seu novo salario é de {} R$'.format(n2))
else:
    n1 = (salario/100) * 15
    n2 = n1 + salario
    print('Seu novo salario é de {} R$'.format(n2))
