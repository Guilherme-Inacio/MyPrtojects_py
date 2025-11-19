frase = str(input('digite algo:')).upper().strip()
print('a letra A aparece {}.'.format(frase.count('A')))
print('a letra A aparece primeiro no espaço {}'.format(frase.find('A')+1))
print('a letra A aparece pela ultima vez no espaço {}.'.format(frase.rfind('A')+1))
