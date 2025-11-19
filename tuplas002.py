times = ('flamengo','vasco','botafogo','fluminense','palmeiras','corinthians','santos','sao paulo',
         'gremio','internacional','atletico mg','cruzeiro','atlhetico pr','bahia','vitoria','sport',
         'juventude','criciuma','bragantino','cuiaba')
print('Os quatro primeiros times sao: {}'.format(times[0:4]))
print('Os ultimos quatro colocados sao: {}'.format(times[16:20]))
print('O bahia esta em {} lugar'.format(times.index('bahia')+1))
print('Esses sao o time em ordem alfabetica:{}'.format(sorted(times)))
