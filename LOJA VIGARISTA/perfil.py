# função para gerenciar o perfil do usuário
def gerenciar_perfil(usuario):
    # loop para exibir os dados cadastrados no login e permite voltar ao menu.
    while True:
        print("\n" + "═" * 35)
        print("          ⚙️ MEU PERFIL            ")
        print("═" * 35)
        print(f"• Nome: {usuario['nome']}")
        print(f"• Idade: {usuario['idade']} anos")
        print("-" * 35)
        print("0 ⬅️ Voltar para o Menu Principal")
        print("═" * 35)

        opcao = input("👉 Escolha uma opção: ").strip()

        if opcao == "0":
            print("\nVoltando ao menu principal...")
            break
        else:
            print("\n⚠️ Opção inválida! Digite 0 para voltar ao menu.")
            input("Pressione ENTER para tentar novamente...")
