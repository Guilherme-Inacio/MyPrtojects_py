num =int(input('digite um numero inteiro para descobrir se ele é impar ou par:'))
resultado = num % 2
if resultado==0:
    print('{} é par!'.format(num))
if resultado==1:
    print('{} é impar!'.format(num))



