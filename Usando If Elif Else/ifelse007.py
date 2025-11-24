a =int(input('Digite um valor:'))
b =int(input('Digite o segundo valor:'))
c =int(input('Digite o terceiro valor:'))
menor = a
if b<c and b<a:
    menor = b
if c<a and c<b:
    menor = c
print('O menor dos tres numeros é o {}'.format(menor))
maior = a
if b>a and b>c:
    maior = b
if c>a and c>b:
    maior = c
print('O maior dos tres numeros é o {}'.format(maior))

