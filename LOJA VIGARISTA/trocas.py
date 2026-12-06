# função para gerenciar as trocas dos produtos
def gerenciar_trocas():
    # loop de repetição para as diretrizes de troca. Caso cliente digite uma opção inválida, o loop retorna
    while True:
        print("\n" + "═" * 40)
        print("        🔁 TROCAS E DEVOLUÇÕES         ")
        print("═" * 40)
        print("📋DIRETRIZES DA LOJA:")
        print("• Prazo de até 7 dias corridos após o recebimento.⏱️")
        print("• A peça deve estar sem sinais de uso e com a etiqueta.🏷️")
        print("• Apresentar o número do pedido ou nota fiscal.📄")
        print("• Peças íntimas e em promoção não possuem troca.🚫")
        print("-" * 40)
        print("0 ⬅️ Voltar para o Menu Principal")
        print("═" * 40)

        opcao = input("👉 Escolha uma opção: ").strip()

        if opcao == "0":
            print("\nVoltando ao menu principal...")
            break  # Encerra o loop e retorna para o menu principal

        else:
            print("\n⚠️ Opção inválida! Digite 0 para voltar ao menu.")
            input("⬅️ Pressione ENTER para tentar novamente...")
