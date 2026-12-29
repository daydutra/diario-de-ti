"""
Exercício 09 - Sistema de cores com match case

Peça uma cor (ex: "vermelho", "azul", "verde") e imprima um significado para cada cor.
Se for uma cor não cadastrada, mostre uma mensagem genérica.
"""

print('Escolha uma cor dentre as opções abaixo e descubra o que ela representa.\n1 - Preto\n2 - Vermelho\n3 - Verde\n4 - Amarelo\n5 - Azul')

opcao=input('Digite a opção desejada: ')

match opcao:
  case '1':
    print('A cor preto representa solidão e introspecção.')
  case '2':
    print('A cor vermelho representa amor e carinho.')
  case '3':
    print('A cor verde representa alegria e companheirismo.')
  case '4':
    print('A cor amarelo representa esperança.')
  case '5':
    print('A cor azul representa paz e segurança.')
  case _:
    print('Opção inválida. Escolha uma dentre as opções apresentadas.')
