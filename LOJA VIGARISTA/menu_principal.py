import carrinho
import produtos
import trocas
import contato
import perfil
import produtos_mais_caros

# função para exibir o menu principal e receber os dados do usuario
def exibir_menu(usuario):
    # loop  de repetição para selecionar as opções do menu. Caso cliente digite uma opção inválida, o loop retorna
    while True:
        print("\n ┈┈┈┈ MENU ┈┈┈┈")
        print("1 - 👜 PRODUTOS")
        print("2 - 🛒 MEU CARRINHO")
        print("3 - 🤝 TROCAS/DEVOLUÇÕES")
        print("4 - 📱 ENTRAR EM CONTATO")
        print("5 - 👤 MEU PERFIL")
        print("6 - 🤑 PRODUTOS + CAROS")
        print("0 - 📌 SAIR")

        opcao = input("\n👉 Escolha uma opção: ").strip()

        # bloco de condição para aceessar as opções do menu, chamando as funções 
        if opcao == "1":
            produtos.executar_loja()
            
        elif opcao == "2":
            carrinho.gerenciar_carrinho()
            
        elif opcao == "3":
            trocas.gerenciar_trocas()
            
        elif opcao == "4":
            contato.exibir_contato()
            
        elif opcao == "5":
            perfil.gerenciar_perfil(usuario)

        elif opcao == "6":
            produtos_mais_caros.mostrar_mais_caros()
            
        elif opcao == "0":
            print("\nSaindo do sistema... Até logo!😊")
            break
        else:
            print("❌ Opção inválida! Digite apenas números de 0 a 6.")
            input("Pressione ENTER para tentar novamente...")
