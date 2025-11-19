num =int(input('digite um numero:'))
u = num//1%10
d = num//10%10
c= num//100%10
m = num//1000%10
print(' a unidade de {} é {}.'.format(num,u))
print('a dezena de {} é {}.'.format(num,d))
print('a centena de {} é {}.'.format(num,c))
print('a milha de {} é {}.'.format(num,m))
