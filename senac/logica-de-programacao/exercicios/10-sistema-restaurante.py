"""
Exercício 10 - Restaurante do Bairro

O senhor Papatudo tem um restaurante e quer começar a organizar os pedidos que os clientes fazem.
Até hoje, ele anota tudo em papéis soltos e já perdeu vários pedidos por causa disso.
Ele sonha com um sistema onde possa registrar cada pedido, colocando o nome do cliente, o prato escolhido, a bebida e se o pedido é para entrega ou retirada.
À medida que os pedidos chegam, ele quer ver todos os pedidos feitos no dia ou até mesmo filtrar para ver apenas os que são para entrega.
Mas ele sabe que às vezes o cliente muda de ideia, então quer poder alterar um pedido já feito, mudando o prato ou a bebida.
E se o pedido for cancelado, precisa remover da lista para não se confundir.
Para sorte de Papatudo vocês estão aqui para ajudá-lo desenvolvendo esse sistema.

O grupo deve: Implementar o sistema até onde conseguir usando listas, dicionários, decisões e repetições.
"""

# Trabalho final do curso realizado em grupo por Dayane, Maiara, Maria e Pietra.

lista_de_pedidos = []
opcao = 0
OPCAO_DE_SAIDA = 5
numero_do_pedido = 0

print('Olá! Bem-vindo ao Winx, seu gerenciador de comandas virtual!\n\nEste é o Menu Principal.\nPara prosseguir, digite a opção desejada:\n')

while opcao != OPCAO_DE_SAIDA:
  opcao = int(input('1 - Cadastrar Pedido\n2 - Listar Pedidos\n3 - Alterar Pedido\n4 - Cancelar Pedido\n5 - Sair\n'))

  match opcao:
    case 1:
      numero_do_pedido += 1

      pedido = {
        'numero_do_pedido' : numero_do_pedido,
        'nome_do_cliente' : input('Digite o nome do cliente: '),
        'prato_escolhido' : input('Digite o prato escolhido: '),
        'bebida_escolhida' : input('Digite a bebida escolhida: '),
        'forma_de_entrega' : input('Digite a forma de entrega (RETIRADA | DELIVERY): '),
        'forma_de_pagamento' : input('Digite a forma de pagamento (DINHEIRO | PIX | CARTÃO): '),

      }

      lista_de_pedidos.append(pedido)

      print('--'*100)

    case 2:
      entrega_retirada = 'RETIRADA'
      entrega_delivery = 'DELIVERY'
      pagamento_dinheiro = 'DINHEIRO'
      pagamento_pix = 'PIX'
      pagamento_cartao = 'CARTAO'

      pedido_para_listar = int(input('Digite a opção desejada:\n\n1 - Listar todos os pedidos\n2 - Listar pedidos pelo TIPO DE ENTREGA\n3 - Listar pedidos pela FORMA DE PAGAMENTO\n'))

      for pedido in lista_de_pedidos:
        if pedido_para_listar == 1:
          print(f"Pedido Nº: {pedido['numero_do_pedido']}\nCliente: {pedido['nome_do_cliente']}\nPrato: {pedido['prato_escolhido']}\nBebida: {pedido['bebida_escolhida']}\nEntrega: {pedido['forma_de_entrega']}\nPagamento: {pedido['forma_de_pagamento']}\n//")

        elif pedido_para_listar == 2:
          listar_pedidos_tipo_de_entrega = int(input('Digite a opção desejada:\n\n1 - Listar pedidos para RETIRADA\n2 - Listar pedidos para DELIVERY\n'))

          for pedido in lista_de_pedidos:
            if listar_pedidos_tipo_de_entrega == 1 and pedido['forma_de_entrega'].upper() == entrega_retirada:
              print(f"Pedido Nº: {pedido['numero_do_pedido']}\nCliente: {pedido['nome_do_cliente']}\nPrato: {pedido['prato_escolhido']}\nBebida: {pedido['bebida_escolhida']}\nEntrega: {pedido['forma_de_entrega']}\nPagamento: {pedido['forma_de_pagamento']}\n//")

            elif listar_pedidos_tipo_de_entrega == 2 and pedido['forma_de_entrega'].upper() == entrega_delivery:
              print(f"Pedido Nº: {pedido['numero_do_pedido']}\nCliente: {pedido['nome_do_cliente']}\nPrato: {pedido['prato_escolhido']}\nBebida: {pedido['bebida_escolhida']}\nEntrega: {pedido['forma_de_entrega']}\nPagamento: {pedido['forma_de_pagamento']}\n//")

            else:
              print('Opção inválida.')

        elif pedido_para_listar == 3:
          listar_pedidos_forma_de_pagamento = int(input('Digite a opção desejada:\n\n1 - Listar pedidos pagos em DINHEIRO\n2 - Listar pedidos pagos por PIX\n3 - Listar pedidos pagos por CARTÃO\n'))

          for pedido in lista_de_pedidos:
            if listar_pedidos_forma_de_pagamento == 1 and pedido['forma_de_pagamento'].upper() == pagamento_dinheiro:
              print(f"Pedido Nº: {pedido['numero_do_pedido']}\nCliente: {pedido['nome_do_cliente']}\nPrato: {pedido['prato_escolhido']}\nBebida: {pedido['bebida_escolhida']}\nEntrega: {pedido['forma_de_entrega']}\nPagamento: {pedido['forma_de_pagamento']}\n//")

            elif listar_pedidos_forma_de_pagamento == 2 and pedido['forma_de_pagamento'].upper() == pagamento_pix:
              print(f"Pedido Nº: {pedido['numero_do_pedido']}\nCliente: {pedido['nome_do_cliente']}\nPrato: {pedido['prato_escolhido']}\nBebida: {pedido['bebida_escolhida']}\nEntrega: {pedido['forma_de_entrega']}\nPagamento: {pedido['forma_de_pagamento']}\n//")

            elif listar_pedidos_forma_de_pagamento == 3 and pedido['forma_de_pagamento'].upper() == pagamento_cartao:
              print(f"Pedido Nº: {pedido['numero_do_pedido']}\nCliente: {pedido['nome_do_cliente']}\nPrato: {pedido['prato_escolhido']}\nBebida: {pedido['bebida_escolhida']}\nEntrega: {pedido['forma_de_entrega']}\nPagamento: {pedido['forma_de_pagamento']}\n//")

            else:
              print('Opção inválida.')

      print('--'*100)

    case 3:
      pedido_para_alterar = int(input('Digite o número do pedido que você deseja alterar: '))

      for pedido in lista_de_pedidos:
        if pedido_para_alterar == pedido['numero_do_pedido']:
          sim_ou_nao = int(input('Deseja alterar o NOME DO CLIENTE?\n1 - Sim\n2 - Não\n'))
          if sim_ou_nao == 1:
            novo_nome = input('Digite o novo nome: ')
            pedido['nome_do_cliente'] = novo_nome

          sim_ou_nao = int(input('Deseja alterar o PRATO ESCOLHIDO?\n1 - Sim\n2 - Não\n'))
          if sim_ou_nao == 1:
            novo_prato = input('Digite o novo prato: ')
            pedido['prato_escolhido'] = novo_prato

          sim_ou_nao = int(input('Deseja alterar a BEBIDA ESCOLHIDA?\n1 - Sim\n2 - Não\n'))
          if sim_ou_nao == 1:
            nova_bebida = input('Digite a nova bebida: ')
            pedido['bebida_escolhida'] = nova_bebida

          sim_ou_nao = int(input('Deseja alterar a FORMA DE ENTREGA?\n1 - Sim\n2 - Não\n'))
          if sim_ou_nao == 1:
            nova_forma_de_entrega = input('Digite a nova forma de entrega: ')
            pedido['forma_de_entrega'] = nova_forma_de_entrega

          sim_ou_nao = int(input('Deseja alterar a FORMA DE PAGAMENTO?\n1 - Sim\n2 - Não\n'))
          if sim_ou_nao == 1:
            nova_forma_de_pagamento = input('Digite a nova forma de pagamento: ')
            pedido['forma_de_pagamento'] = nova_forma_de_pagamento

    case 4:
      pedido_para_cancelar = int(input('Digite o número do pedido que você deseja cancelar: '))

      pedido_encontrado = False

      for pedido in lista_de_pedidos:
        if pedido_para_cancelar == pedido['numero_do_pedido']:
          pedido_encontrado = True
          lista_de_pedidos.remove(pedido)
          print('Pedido encontrado e cancelado com sucesso.')
          break

      if pedido_encontrado == False:
        print('Pedido não cadastrado.')

      print('--'*100)

    case 5:
      print('Programa encerrado com sucesso. Obrigado por usar o Winx!')

    case _:
      print('Opção inválida. Escolha uma das opções disponíveis no Menu Principal.')

      print('--'*100)
