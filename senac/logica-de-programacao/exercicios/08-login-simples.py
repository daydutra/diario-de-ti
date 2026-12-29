"""
Exercício 08 - Login simples

Leia um nome de usuário e uma senha.
Se for "admin" e "1234", mostre "Acesso permitido", senão "Acesso negado".
"""

usuario=(input('Insira seu nome de usuário: '))
senha=(input('Insira sua senha: '))

USUARIO_VALIDO='admin'
SENHA_VALIDA='1234'

if usuario == USUARIO_VALIDO and senha == SENHA_VALIDA:
  print('Acesso permitido.')
else:
  print('Acesso negado.')
