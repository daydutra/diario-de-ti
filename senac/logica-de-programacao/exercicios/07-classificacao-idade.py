"""
Exercício 07 - Classificação por idade

Peça a idade da pessoa e mostre:
- Até 12: Criança
- 13 a 17: Adolescente
- 18 a 59: Adulto
- 60+: Idoso
"""

idade=int(input('Olá! Informe sua idade: '))

IDADE_LIMITE_CRIANÇA=12
IDADE_LIMITE_ADOLESCENTE=17
IDADE_LIMITE_ADULTO=59

if idade <= IDADE_LIMITE_CRIANÇA:
  print('Você é criança.')
elif idade <= IDADE_LIMITE_ADOLESCENTE:
  print('Você é adolescente.')
elif idade <= IDADE_LIMITE_ADULTO:
  print('Você é adulto.')
else:
  print('Você é idoso.')
