cont = 'zero','um','dois','tres','quatro','cinco','seis','sete','oito','nove','dez'
while True:
    num= int(input('Digite um numero e veja a sua forma por extenso:'))
    if 0<=num<=10:
        break
    print('Tente novamente')
print(f'O numero que voce digitou é o {cont[num]}')