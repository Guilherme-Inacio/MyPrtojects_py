valoremprestimo =int(input('Qual o valor do emprestimo:'))
salario =int(input('Qual o seu salario:'))
tempopagamento =int(input('Quanto tempo de pagamento:'))
a= tempopagamento * 12
b= valoremprestimo/a #valor das parcelas
c =salario * 30 / 100  #30% do salario
if b>c:
    print('O emprestimo esta NEGADO!')
    print('O valor do emprestimo vai ser de {} parcelas de {}R$. Que é MAIOR que 30% do seu salario, que é igual a {}R$'.format(a,b,c))
else:
    print('O emprestimo esta APROVADO')
    print('O valor do emprestimo vai ser de {} parcelas de {}R$. Que é MENOR que 30% do seu salario, que é igual a {}R$.'.format(a,b,c))




