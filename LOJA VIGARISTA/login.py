# função para validar a idade do usuário
def validar_idade(valor_idade):
    try:
        idade = int(str(valor_idade).strip())
        return 0 < idade <= 100
    except (ValueError, TypeError):
        return False

# função para realizar o login do usuário
def realizar_login():
    print("=" * 60)
    print("Seja muito bem-vindo(a) à LOJA VIGARISTA!😊")
    input("Pressione ENTER para começar...")
    print("=" * 60)

    
    # Validação simples do Nome.
    while True:
        # Coletando nome do usuário
        nome = input("Digite o seu nome: ").strip()
        
        # variável sentinela para verificar se tem numeros no nome
        tem_numero = False
        
        # Laço para olhar letra por letra para ver se tem algum número misturado
        for caractere in nome:
            if caractere in "0123456789":
                tem_numero = True
                break
        
        # Se o nome estiver vazio ou tiver números, dá erro
        if nome == "" or tem_numero:
            print("⚠️ Nome inválido! Não use números ou deixe em branco.")
        else:
            break
    
    # Validação simples para garantir que a idade seja um número
    while True:
        entrada_idade = input("Digite a sua idade: ")
        if validar_idade(entrada_idade):
            idade = int(entrada_idade.strip())
            break
        print("⚠️ Por favor, digite uma idade real entre 1 e 100 anos.")

    print("-" * 40)
    print(f"Perfeito, {nome}! Você está pronto para acessar a nossa loja.✅")
    input("Pressione ENTER para acessar...")
    
    # Retorna um dicionário com os dados para serem usados em outros arquivos
    return {
        "nome": nome,
        "idade": idade
    }
