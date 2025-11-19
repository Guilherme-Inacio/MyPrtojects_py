palavras = ('palavra','aprender','teclado','musica','vogal','macaco')
for p in palavras:
    print('\nna palavra {} temos as vogais: '.format(p.upper(),end=''))
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')