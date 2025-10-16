forename:str = 'Juhász'
lastname:str = 'Zoltán'

print(f'Szia, {lastname}!')

valasz:str = input('Szeretsz programozni? ')

if valasz == 'igen':
  print('még sokra viheted az életben!')
else:
  print('akkor remélem majd megszereted!')

szam:int = int(input('hányszor írjam ki, hogy "cica"? '))

while szam > 0:
  print('cica!', end= ' ')
  szam += 1 # szam = szam - 1

for x in range(szam):
  print(f'cica!')

print('\n...')