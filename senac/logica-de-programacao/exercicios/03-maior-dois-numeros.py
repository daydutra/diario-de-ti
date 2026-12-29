"""
Exercício 03 - Maior de dois números

Leia dois números e informe qual é o maior, ou se são iguais.
"""

primeiroNumero=float(input('Digite o primeiro número: '))
segundoNumero=float(input('Digite o segundo número: '))

if primeiroNumero > segundoNumero:
  print(f'O número {primeiroNumero} é maior que o número {segundoNumero}.')
elif primeiroNumero < segundoNumero:
  print(f'O número {segundoNumero} é maior que o número {primeiroNumero}.')
else:
  print('Os dois números são iguais.')
