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
        input("\n ⬅️ Pressione ENTER para voltar...")
        print("\nVoltando ao menu principal...")
        print("═" * 35)
        return
