valor=float(input('informe o valor do produto:'))
print(''' FORMAS DE PAGAMENTO
[ 1 ] DINHEIRO/ A VISTA
[ 2 ] A VISTA NO CARTAO
[ 3 ] NO CARTAO EM 2 VEZES
[ 4 ] NO CARTAO EM 3 VEZES OU MAIS''')
opçao=int(input('Qual a opçao:'))
if opçao == 1:
    a=valor*10/100
    d=valor-a
    p=valor-d
    print('O produto recebeu um desconto de {:.2f}R$, e de {:.2f}R$ vai para {:.2f}R$.'.format(p,valor,d))
elif opçao == 2:
    a=valor*5/100
    d=valor-a
    p=valor-d
    print('O produto recebeu um desconto de {:.2f}R$, e de {:.2f}R$ vai para {:.2f}R$.'.format(p,valor,d))
elif opçao == 3:
    print('O produto nao recebeu desconto, e vai custar o preço original de {:.2f}R$.'.format(valor))
elif opçao == 4:
    t=valor*20/100
    a=valor+t
    p=a-valor
    print('O produto recebeu um acrescimo de {:.2f}R$ pela forma de pagamento, e de {:.2f}R$ vai custar {:.2f}R$.'.format(p,valor,a))




