from time import sleep
l1 = float(input('digite o comprimento do lado 1:'))
l2 = float(input('digite o comprimento do lado 2:'))
l3 = float(input('digite o comprimento do lado 3:'))
print('Sera que essas tres linhas podem formar um triangulo?')
print('---PROCESSANDO---')
sleep(2)
if l1>l2+l3 or l2>l1+l3 or l3>l1+l2:
    print('NAO podem formar um triangulo.')
else:
    print('Podem SIM formar um triangulo.')



