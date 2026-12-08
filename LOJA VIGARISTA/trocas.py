# função para gerenciar as trocas dos produtos
def gerenciar_trocas():
    # loop de repetição para as diretrizes de troca. Caso cliente digite uma opção inválida, o loop retorna
    while True:
        print("\n" + "═" * 60)
        print("        🔁 TROCAS E DEVOLUÇÕES         ")
        print("═" * 60)
        print("📋DIRETRIZES DA LOJA:")
        print("• Prazo de até 7 dias corridos após o recebimento.⏱️")
        print("• A peça deve estar sem sinais de uso e com a etiqueta.🏷️")
        print("• Apresentar o número do pedido ou nota fiscal.📄")
        print("• Peças íntimas e em promoção não possuem troca.🚫")
        print("-" * 40)
        input("\n ⬅️ Pressione ENTER para voltar...")
        print("\nVoltando ao menu principal...")
        print("═" * 60)
        return
