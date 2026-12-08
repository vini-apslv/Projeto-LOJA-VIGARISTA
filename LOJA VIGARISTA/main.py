import os
import login
import menu_principal

# Apaga o carrinho antigo sempre que o programa é iniciado, com o os.remove
if os.path.exists("carrinho.csv"):
    os.remove("carrinho.csv")
    
# Aqui é a nossa base do programa. Sem essa função main, o programa não consegue iniciar. É como a nossa porta de entrada
def main():
    # 1. Faz o login uma única vez e guarda o resultado
    usuario = login.realizar_login()
    
    # 2. Verifica se o login deu certo usando a variável que já guardamos
    if usuario:
        print("\n" + "=" * 60)
        print("Acessando a Loja Vigarista....")
        print("=" * 60)
        print("\n[Sistema] Login realizado com sucesso!")
        
        # Abre o menu principal após a verificação de nome e idade e envia os dados usuário para dentro do menu
        menu_principal.exibir_menu(usuario)
    else:
        print("\nLogin falhou ou foi cancelado. Acesso negado.")


# Bloco de segurança: garante que o programa só rode se este arquivo for o principal
if __name__ == "__main__":
    main() 
    
