# O import os serve para interagir com o sistema operacional, no nosso caso, usamos ele para verificar se o arquivo existe (os.path.exists). Resumindo, ele vai rondar o programa 
import os
import csv
import salvar_no_carrinho

# função para gerenciar o carrinho do nosso cliente
def gerenciar_carrinho():
    print("\n" + "=" * 60)
    print("      🛒 MEU CARRINHO - LOJA VIGARISTA     ")
    print("=" * 60)
    
    # Verificação se o arquivo do carrinho existe, usando o import os. Caso não exista, o carrinho está vazio.
    if not os.path.exists("carrinho.csv"):
        print("🛒 Seu carrinho está vazio!")
        print("=" * 60)
        input("\nPressione ENTER para voltar ao Menu Principal...")
        return

    # Validação para saber se realmente o carrinho está vazio.
    tem_itens = False
    total = 0.0

    print("📦 Itens adicionados:\n")

    # Abre o carrinho.csv para ler os produtos salvos. o "r" serve para apenas ler o arquivo. ("a" adiciona no final ,"w" apaga tudo e escreve do zero, "r" apenas le o arquivo.)
    with open("carrinho.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            tem_itens = True
            if linha: # Pula linhas vazias
                # A ordem no CSV é: [id, nome, categoria, preco]
                _, nome, categoria, preco = linha
                valor_item = float(preco)
                total += valor_item
                print(f"- {nome} ({categoria}) ............ R$ {valor_item:.2f}")

    # O programa automaticamente mostra que o carrinho está vazio quando não houver o arquivo carrinho.csv. Porém, para medidas protetivas, se de alguma maneira existir um carrinho.csv vazio e sem itens, usamos a variável "tem_itens" para fazer uma validação rápida e evitar quebras no programa.
    if not tem_itens:
        print("🛒 Seu carrinho está vazio!")
    else:
        print("-" * 60)
        print(f"💰 VALOR TOTAL: R$ {total:.2f}")
        print("-" * 60)
        print(f"Escolha o método pagamento:")
        print(f"❖  R$ {total:.2f} (PIX)")
        print(f"💳 OU 3X DE R$ {total / 3:.2f} (CARTÃO)")

    print("=" * 35)

    # Laço de repetição para garantir que o usuário digite uma opção válida
    while True:
        print("\nO que você deseja fazer?")
        print("[1] 🛍️ Pagar no PIX")
        print("[2] 🛍️ Pagar no CARTÃO")
        print("[0] ⬅️ Voltar ao Menu Principal")
        
        opcao = input("👉 Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n✅ Compra finalizada com sucesso! Obrigado por comprar na Loja Vigarista.")
            
            # Apaga o carrinho atual, pois a compra foi concluída
            if os.path.exists("carrinho.csv"):
                os.remove("carrinho.csv")
                    
            input("\nPressione ENTER para voltar ao Menu Principal...")
            break

        elif opcao == "2":
            print("\n✅ Compra finalizada com sucesso! Obrigado por comprar na Loja Vigarista.")
            if os.path.exists("carrinho.csv"):
                os.remove("carrinho.csv")
            break

        elif opcao == "0":
            # Apenas sai da função e volta ao menu principal
            return
        else:
            print("\n❌ Opção inválida! Digite apenas [1] para finalizar ou [0] para voltar.")
    
