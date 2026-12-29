"""
Exercício 02 - Par ou ímpar

Leia um número e informe se ele é par ou ímpar usando if.
"""

numero=float(input('Digite um número qualquer: '))

DIVISOR=2
RESTO=0

if numero%DIVISOR == RESTO:
  print(f'O número {numero} é par.')
else:
  print(f'O número {numero} é ímpar.')
