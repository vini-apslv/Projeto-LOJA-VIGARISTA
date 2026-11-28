# O import os serve para interagir com o sistema operacional, no nosso caso, usamos ele para verificar se o arquivo existe (os.path.exists). Resumindo, ele vai rondar o programa 
import os
import csv

# função para gerenciar o carrinho do nosso cliente
def gerenciar_carrinho():
    print("\n" + "=" * 35)
    print("      MEU CARRINHO - LOJA VIGARISTA     ")
    print("=" * 35)
    
    # Verificação se o arquivo do carrinho existe, usando o import os
    if not os.path.exists("carrinho.csv"):
        print("🛒 Seu carrinho está vazio!")
        print("=" * 35)
        input("\nPressione ENTER para voltar ao Menu Principal...")
        return

    total = 0.0
    tem_itens = False

    print("Itens adicionados:\n")

    # Abre o carrinho.csv para ler os produtos salvos. o "r" serve para apenas ler o arquivo. ("a" adiciona no final ,"w" apaga tudo e escreve do zero, "r" apenas le o arquivo.)
    with open("carrinho.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            if linha: # Pula linhas vazias
                tem_itens = True
                # A ordem no CSV é: [id, nome, categoria, preco]
                _, nome, categoria, preco = linha
                preco_float = float(preco)
                total += preco_float
                print(f"- {nome} ({categoria}) ............ R$ {preco_float:.2f}")

    if not tem_itens:
        print("🛒 Seu carrinho está vazio!")
    else:
        print("-" * 35)
        print(f"💰 VALOR TOTAL: R$ {total:.2f}")

    print("=" * 35)
    input("\nPressione ENTER para voltar ao Menu Principal...")
