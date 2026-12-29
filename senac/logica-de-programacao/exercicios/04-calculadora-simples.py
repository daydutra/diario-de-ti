"""
Exercício 04 - Calculadora simples com match case

Peça dois números e uma operação (+, -, *, /).
Use match case para realizar a operação e mostrar o resultado.
"""

primeiroNumero=float(input('Digite o primeiro número: '))
segundoNumero=float(input('Digite o segundo número: '))

soma=primeiroNumero+segundoNumero
subtracao=primeiroNumero-segundoNumero
multiplicacao=primeiroNumero*segundoNumero
divisao=primeiroNumero/segundoNumero

print('Escolha uma das opções abaixo:')
print('1 - Somar\n2 - Subtrair\n3 - Multiplicar\n4 - Dividir')

opcao=input('Digite a opção desejada: ')

match opcao:

  case '1':
    print(f'{soma}')
  case '2':
    print(f'{subtracao}')
  case '3':
    print(f'{multiplicacao}')
  case '4':
    print(f'{divisao}')
  case _:
    print('Erro na operação. Opção inválida.')
