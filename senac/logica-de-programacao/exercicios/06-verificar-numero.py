"""
Exercício 06 - Verificar se um número está entre 10 e 50 (inclusive)

Mostre uma mensagem indicando se está ou não dentro desse intervalo.
"""

numero=float(input('Digite um número: '))

INICIO_INTERVALO=10
FINAL_INTERVALO=50

if numero >= INICIO_INTERVALO and numero <= FINAL_INTERVALO:
  print(f'O número {numero} está no intervalo.')
else:
  print(f'O número {numero} não está no intervalo.')
