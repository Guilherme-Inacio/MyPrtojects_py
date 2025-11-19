from time import sleep
n1 = int(input('digite o primeiro numero:'))
n2 = int(input('digite o segundo numero:'))
opcao = 0
while opcao != 5:
    sleep(2)
    print('-**-'*20)
    opcao = int(input('''Agora escolha o que voce pretende fazer com os numeros informados:
[ 1 ] SOMAR
[ 2 ] MULTIPLICAR
[ 3 ] SABER QUAL É O MAIOR
[ 4 ] NOVOS NUMEROS
[ 5 ] SAIR DO PROGRAMA
DIGITE AQUI:'''))
    if opcao == 5:
        print('ENCERRANDO... AGUARDE...')
        sleep(2)
        print('PROGRAMA ENCERRADO. VOLTE SEMPRE!')
    elif opcao == 1:
        soma = n1 + n2
        print('A soma dos numeros {} e {} é igual a {}'.format(n1,n2,soma))
    elif opcao == 2:
        multi = n1 * n2
        print('O numero {} vezes o numero {} é igual a {}'.format(n1,n2,multi))
    elif opcao == 3:
        if n1>n2:
            maior = n1
        else:
            maior = n2
        print('de {} e {} o maior numero é o {}'.format(n1,n2,maior))
    elif opcao == 4:
        print('Digite os numeros novos')
        n1 = int(input('digite o primeiro valor:'))
        n2 = int(input('digite o segundo valor:'))
    else:
        print('OPÇAO INVALIDA')





