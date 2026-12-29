"""
Exercício 05 - Número positivo, negativo ou zero

Leia um número e diga se ele é positivo, negativo ou igual a zero.
"""

numero=float(input('Digite um número: '))

VALOR_REFERENCIA=0

if numero > VALOR_REFERENCIA:
  print(f'O número {numero} é positivo.')
elif numero < VALOR_REFERENCIA:
  print(f'O número {numero} é negativo.')
else:
  print('Este número é igual a 0 (zero).')
