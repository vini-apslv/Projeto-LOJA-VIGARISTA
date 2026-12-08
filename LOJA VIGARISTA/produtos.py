import salvar_no_carrinho

catalogo = [
  {"id":"1", "nome": "Óculos de Sol Vigarista", "categoria": "Cabeça", "preco": 89.90},
  {"id":"2", "nome": "Boné Vigarista", "categoria": "Cabeça", "preco": 39.90},
  {"id":"3", "nome": "Touca Rosinha da Penélope", "categoria": "Cabeça", "preco": 29.90},
  {"id":"4", "nome": "Chapéu do Mutley", "categoria": "Cabeça", "preco": 59.90},
  {"id":"5", "nome": "Bandana da Corrida Maluca", "categoria": "Cabeça", "preco": 19.90},
  {"id":"6", "nome": "Camiseta Estampada", "categoria": "Corpo", "preco": 50.00},
  {"id":"7", "nome": "Jaqueta do Dick", "categoria": "Corpo", "preco": 119.90},
  {"id":"8", "nome": "Moletom do Mutley", "categoria": "Corpo", "preco": 99.90},
  {"id":"9", "nome": "Vestido da Penélope", "categoria": "Corpo", "preco": 79.90},
  {"id":"10", "nome": "Colete Vigarista", "categoria": "Corpo", "preco": 69.90},
  {"id":"11", "nome": "Calça Vigarista", "categoria": "Pernas", "preco": 89.90},
  {"id":"12", "nome": "Shorts da Corrida", "categoria": "Pernas", "preco": 49.90},
  {"id":"13", "nome": "Legging Maluca", "categoria": "Pernas", "preco": 59.90},
  {"id":"14", "nome": "Calça do Dick", "categoria": "Pernas", "preco": 99.90},
  {"id":"15", "nome": "Meia do Mutley", "categoria": "Pés", "preco": 19.90},
  {"id":"16", "nome": "Tênis Vigarista", "categoria": "Pés", "preco": 149.90},
  {"id":"17", "nome": "Chinelo do Mutley", "categoria": "Pés", "preco": 67.00},
  {"id":"18", "nome": "Pantufa da Corrida Maluca", "categoria": "Pés", "preco": 59.90},
  {"id":"19", "nome": "Bota do Dick", "categoria": "Pés", "preco": 179.90},
  {"id":"20", "nome": "Sapatilha da Penélope", "categoria": "Pés", "preco": 89.90}
]

# função para executar nossa loja
def executar_loja():
    while True:
      print("\n⊰═════LOJA VIGARISTA═════⊱")
      print("Muito bem! Aqui estão os produtos, qual categoria você deseja?")
      print("1: Cabeça")
      print("2: Corpo")
      print("3: Pernas")
      print("4: Pés")
      print("0: Voltar ao Menu Principal")

      categoria = input("\n👉 Digite a opção desejada: ").strip()
      # condição para escolher a categoria dos produtos desejados
      if categoria == "1":
        categoria_escolhida = "Cabeça"
      elif categoria == "2":
        categoria_escolhida = "Corpo"
      elif categoria == "3":
        categoria_escolhida = "Pernas"
      elif categoria == "4":
        categoria_escolhida = "Pés"
      elif categoria == "0":
        break  
      else:
        print("\n[Erro]❌ Opção inválida!")
        continue

      # loop para escolher o id do produto, caso não encontre ou não exista, ERRO!
      while True:
        print(f"\nAqui estão alguns produtos para {categoria_escolhida.lower()}:")
        print("")

        for produto in catalogo:
          if produto["categoria"] == categoria_escolhida:
            print(f'{produto["id"]}: {produto["nome"]} - R$ {produto["preco"]:.2f}')
            print("-" * 60)

        print("0: Voltar")

        escolha = input("\nDigite o ID do produto ou 0 para voltar: ").strip()

        if escolha == "0":
          break
      
        produto_encontrado = False
        

        for produto in catalogo:
          if produto["id"] == escolha and produto["categoria"] == categoria_escolhida:
            print(f'\n[Sucesso]✅ Produto adicionado: {produto["nome"]} (R$ {produto["preco"]:.2f})')
            salvar_no_carrinho.salvar_no_carrinho(produto)
            produto_encontrado = True
          

        if not produto_encontrado:
          print("\n[Erro]❌ Produto não encontrado!")

        print("=" * 80)
