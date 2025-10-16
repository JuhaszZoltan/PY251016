pwd:str = '1234'

# while <condition>:
# --> <iterp. if condotion is True>

while input('adja meg a jelszavát: ') != pwd:
  print('hibás, próbáld újra!')

while True:
  proba = input('adja meg a jelszavát: ')
  if proba == pwd:
    break
  else:
    print('nem jó, próbáld újra!')

print('sikeresen bejelentkeztél!')