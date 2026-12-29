"""
Exercício 01 - Verificação de maioridade

Peça o ano de nascimento e o ano atual.
Calcule a idade e diga se a pessoa é maior de idade (18 ou mais).
"""

anoNascimento=int(input('Digite seu ano de nascimento: '))
anoAtual=int(input('Digite o ano atual: '))

MAIORIDADE=18

idade=anoAtual-anoNascimento

if idade >= MAIORIDADE:
  print('Você é maior de idade.')
else:
  print('Você é menor de idade.')
